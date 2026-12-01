"""Exercise valid files, real format detection, failures and CLI exit codes."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_image.py"
SPEC = importlib.util.spec_from_file_location("verify_image", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class VerifyImageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        # Tiny binary PGM test fixture, not an illustration or production asset.
        self.path = Path(self.temp.name) / "fixture.pgm"
        self.data = b"P5\n4 3\n255\n" + bytes(range(12))
        self.path.write_bytes(self.data)

    def test_actual_metadata_and_original_hash_without_mutation(self):
        result = MODULE.verify_image(self.path, "PPM", (4, 3))
        self.assertEqual(result["status"], "OK")
        self.assertEqual((result["width_px"], result["height_px"]), (4, 3))
        self.assertEqual(result["sha256"], hashlib.sha256(self.data).hexdigest())
        self.assertEqual(self.path.read_bytes(), self.data)

    def test_extension_does_not_override_detected_format(self):
        disguised = self.path.with_suffix(".png")
        disguised.write_bytes(self.data)
        result = MODULE.verify_image(disguised, "PNG")
        self.assertEqual(result["status"], "ERROR")
        self.assertEqual(result["format"], "PPM")

    def test_wrong_ratio(self):
        self.assertEqual(MODULE.verify_image(self.path, expected_ratio=(1, 1))["status"], "ERROR")

    def test_missing_file(self):
        self.assertEqual(MODULE.verify_image(self.path.with_name("missing.png"))["status"], "ERROR")

    def test_corrupt_image(self):
        self.path.write_bytes(b"not an image")
        self.assertEqual(MODULE.verify_image(self.path)["status"], "ERROR")

    def test_truncated_pixels_fail_full_decode(self):
        self.path.write_bytes(self.data[:-8])
        self.assertEqual(MODULE.verify_image(self.path)["status"], "ERROR")

    def test_cli_json_and_exit_codes(self):
        for extra, expected in [([], 0), (["--expected-format", "PNG"], 1)]:
            with self.subTest(extra=extra):
                result = subprocess.run([sys.executable, str(SCRIPT), str(self.path), *extra], capture_output=True, text=True)
                self.assertEqual(result.returncode, expected)
                self.assertEqual(json.loads(result.stdout)["status"], "OK" if expected == 0 else "ERROR")

    def test_invalid_ratio_is_usage_error(self):
        for ratio in ["0:1", "4:0", "-1:3", "4:3:2", "wide"]:
            with self.subTest(ratio=ratio):
                result = subprocess.run([sys.executable, str(SCRIPT), str(self.path), f"--expected-ratio={ratio}"], capture_output=True, text=True)
                self.assertEqual(result.returncode, 2)


    def test_noel_frame_reports_cut_ink_and_writes_preview(self):
        from PIL import Image

        for x, expected_exit in [(135, 1), (136, 0), (1311, 0), (1312, 1)]:
            with self.subTest(x=x):
                image = Image.new("L", (1448, 1086), 255)
                image.putpixel((x, 0), 0)
                source = self.path.with_name(f"source-{x}.png")
                preview = self.path.with_name(f"preview-{x}.png")
                image.save(source)
                original = source.read_bytes()
                result = subprocess.run(
                    [sys.executable, str(SCRIPT), str(source),
                     "--canva-model", "noel", "--crop-preview", str(preview)],
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, expected_exit, result.stderr)
                frame = json.loads(result.stdout)["frame"]
                self.assertEqual(frame["crop_bbox"], [136, 0, 1312, 1086])
                self.assertEqual(frame["ink_pixels_outside"], expected_exit)
                with Image.open(preview) as cropped:
                    self.assertEqual(cropped.size, (1176, 1086))
                self.assertEqual(source.read_bytes(), original)



class StyleCheckTests(unittest.TestCase):
    """Contrôles de la charte : couleur, gris, fond, ratio par type, taille, extension."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)

    def make(self, name, size=(600, 600), draw=None, mode="RGB", save_format="PNG"):
        from PIL import Image, ImageDraw

        image = Image.new(mode, size, (255, 255, 255) if mode == "RGB" else 255)
        if draw:
            draw(ImageDraw.Draw(image), size)
        path = self.dir / name
        image.save(path, save_format)
        return path

    @staticmethod
    def ring(d, size):
        d.ellipse((150, 150, 450, 450), outline=(0, 0, 0), width=8)

    def test_clean_black_and_white_is_ok_with_metrics(self):
        path = self.make("clean.png", draw=self.ring)
        result = MODULE.verify_image(path, "PNG", style_check=True)
        self.assertEqual(result["status"], "OK")
        self.assertNotIn("warnings", result)
        self.assertGreater(result["metrics"]["stroke_px"], 4)
        self.assertLess(result["metrics"]["stroke_px"], 12)

    def test_style_check_is_off_by_default(self):
        path = self.make("red.png", draw=lambda d, s: d.rectangle((100, 100, 500, 500), fill=(255, 0, 0)))
        result = MODULE.verify_image(path, "PNG")
        self.assertEqual(result["status"], "OK")
        self.assertNotIn("metrics", result)

    def test_color_is_an_error(self):
        path = self.make("red.png", draw=lambda d, s: d.rectangle((100, 100, 500, 500), fill=(255, 0, 0)))
        result = MODULE.verify_image(path, "PNG", style_check=True)
        self.assertEqual(result["status"], "ERROR")
        self.assertTrue(any("Couleur" in e for e in result["errors"]))

    def test_grey_fill_is_a_warning_not_a_failure(self):
        path = self.make("grey.png", draw=lambda d, s: (self.ring(d, s), d.rectangle((250, 250, 350, 350), fill=(128, 128, 128))))
        result = MODULE.verify_image(path, "PNG", style_check=True)
        self.assertEqual(result["status"], "WARN")
        self.assertTrue(any("gris" in w for w in result["warnings"]))

    def test_tinted_background_is_a_warning(self):
        path = self.make("tint.png", draw=lambda d, s: (d.rectangle((0, 0, 600, 600), fill=(238, 238, 238)), self.ring(d, s)))
        result = MODULE.verify_image(path, "PNG", style_check=True)
        self.assertEqual(result["status"], "WARN")
        self.assertTrue(any("Fond" in w for w in result["warnings"]))

    def test_thin_antialias_edges_do_not_trigger_grey_warning(self):
        from PIL import Image, ImageFilter

        path = self.make("soft.png", draw=self.ring)
        with Image.open(path) as image:
            image.filter(ImageFilter.GaussianBlur(1)).save(path, "PNG")
        self.assertEqual(MODULE.verify_image(path, "PNG", style_check=True)["status"], "OK")

    def test_type_ratio_in_cli(self):
        solo_wrong = self.make("tall.png", size=(400, 600), draw=self.ring)
        solo_ok = self.make("square.png", draw=self.ring)
        context_ok = self.make("wide.png", size=(800, 600), draw=self.ring)
        cases = [
            (solo_wrong, "solo", 1),
            (solo_ok, "solo", 0),
            (context_ok, "en-contexte", 0),
            (solo_ok, "en-contexte", 1),
            (solo_wrong, "scene", 0),
        ]
        for path, kind, expected in cases:
            with self.subTest(file=path.name, type=kind):
                run = subprocess.run([sys.executable, str(SCRIPT), str(path), "--type", kind], capture_output=True, text=True)
                self.assertEqual(run.returncode, expected)

    def test_explicit_ratio_overrides_type(self):
        path = self.make("wide.png", size=(800, 600), draw=self.ring)
        run = subprocess.run([sys.executable, str(SCRIPT), str(path), "--type", "solo", "--expected-ratio", "4:3"], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0)

    def test_min_size(self):
        path = self.make("small.png", size=(300, 300), draw=lambda d, s: d.ellipse((50, 50, 250, 250), outline=(0, 0, 0), width=6))
        self.assertEqual(MODULE.verify_image(path, "PNG", min_size=300)["status"], "OK")
        self.assertEqual(MODULE.verify_image(path, "PNG", min_size=301)["status"], "ERROR")

    def test_png_without_png_extension_is_flagged(self):
        path = self.make("capture", draw=self.ring)
        result = MODULE.verify_image(path, "PNG")
        self.assertEqual(result["status"], "WARN")
        self.assertTrue(any("extension" in w for w in result["warnings"]))

    def test_stroke_range_warning(self):
        path = self.make("ring.png", draw=self.ring)
        self.assertEqual(MODULE.verify_image(path, "PNG", style_check=True, stroke_range=(4, 12))["status"], "OK")
        result = MODULE.verify_image(path, "PNG", style_check=True, stroke_range=(20, 30))
        self.assertEqual(result["status"], "WARN")

    def test_transparency_is_flagged(self):
        from PIL import Image

        path = self.dir / "alpha.png"
        Image.new("RGBA", (200, 200), (0, 0, 0, 0)).save(path)
        result = MODULE.verify_image(path, "PNG", style_check=True)
        self.assertTrue(any("Transparence" in w for w in result["warnings"]))

    def test_warn_exits_zero_and_invalid_options_are_usage_errors(self):
        path = self.make("capture", draw=self.ring)
        run = subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0)
        self.assertEqual(json.loads(run.stdout)["status"], "WARN")
        for option in ["--stroke-range=8:4", "--stroke-range=a:b", "--min-size=0", "--min-size=x", "--type=cover"]:
            with self.subTest(option=option):
                bad = subprocess.run([sys.executable, str(SCRIPT), str(path), option], capture_output=True, text=True)
                self.assertEqual(bad.returncode, 2)


if __name__ == "__main__":
    unittest.main()
