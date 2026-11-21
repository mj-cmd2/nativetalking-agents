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


if __name__ == "__main__":
    unittest.main()
