#!/usr/bin/env python3
"""Inspect an image without changing it; emit JSON and a meaningful exit code."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import warnings

# Ratios imposés par la charte selon le type ; `scene` est fixé par le brief.
TYPE_RATIOS = {"solo": (1, 1), "en-contexte": (4, 3)}

# Seuils du contrôle de style (illustrations intérieures uniquement, pas les couvertures).
CHROMA_MIN = 40            # écart max-min RVB à partir duquel un pixel est coloré
COLOR_MAX_PCT = 0.05       # % de pixels colorés toléré ; au-delà : erreur
GREY_RANGE = (70, 225)     # niveaux considérés comme gris (hors contours lissés)
GREY_FILL_MAX_PCT = 0.01   # % d'aplats gris toléré ; au-delà : avertissement
NEARWHITE_RANGE = (225, 250)
NEARWHITE_MAX_PCT = 0.1    # % de fond quasi blanc non uniforme toléré ; au-delà : avertissement
ERODE = 7                  # taille du noyau d'érosion : ignore les lisérés de contours


def parse_ratio(value):
    try:
        width, height = (int(part) for part in value.split(":"))
        if width <= 0 or height <= 0:
            raise ValueError
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Le ratio doit être positif, par exemple 4:3.") from exc
    return width, height


def parse_range(value):
    try:
        low, high = (float(part) for part in value.split(":"))
        if low <= 0 or high <= low:
            raise ValueError
    except ValueError as exc:
        raise argparse.ArgumentTypeError("La plage doit être MIN:MAX en pixels, par exemple 4:8.") from exc
    return low, high


def parse_size(value):
    try:
        size = int(value)
        if size <= 0:
            raise ValueError
    except ValueError as exc:
        raise argparse.ArgumentTypeError("La taille minimale doit être un entier positif de pixels.") from exc
    return size


def flatten_on_white(image):
    from PIL import Image

    rgba = image.convert("RGBA")
    white = Image.new("RGBA", rgba.size, "white")
    return Image.alpha_composite(white, rgba).convert("RGB")


def inspect_frame(image, frame_size):
    width, height = image.size
    frame_width, frame_height = frame_size
    crop_width = min(width, max(1, round(height * frame_width / frame_height)))
    crop_height = min(height, max(1, round(width * frame_height / frame_width)))
    left = (width - crop_width) // 2
    top = (height - crop_height) // 2
    bounds = (left, top, left + crop_width, top + crop_height)

    flat = flatten_on_white(image)
    ink = flat.convert("L").point(lambda value: 255 if value < 128 else 0)
    visible_ink = ink.crop(bounds)
    return {
        "crop_bbox": bounds,
        "ink_pixels_outside": ink.histogram()[255] - visible_ink.histogram()[255],
    }, flat.crop(bounds)


def style_metrics(image):
    """Mesure couleur, aplats gris, fond et épaisseur de trait ; ne modifie pas l'image."""
    from PIL import ImageChops, ImageFilter

    alpha_min = image.convert("RGBA").getchannel("A").getextrema()[0]
    flat = flatten_on_white(image)
    gray = flat.convert("L")
    width, height = gray.size
    total = width * height

    red, green, blue = flat.split()
    high = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    low = ImageChops.darker(ImageChops.darker(red, green), blue)
    colored = sum(ImageChops.subtract(high, low).histogram()[CHROMA_MIN + 1:])

    def eroded_area(lo, hi):
        mask = gray.point(lambda v: 255 if lo < v < hi else 0).filter(ImageFilter.MinFilter(ERODE))
        return mask.histogram()[255]

    grey = eroded_area(*GREY_RANGE)
    nearwhite = eroded_area(NEARWHITE_RANGE[0] - 1, NEARWHITE_RANGE[1])

    dark = gray.point(lambda v: 255 if v < 128 else 0)
    dark_area = dark.histogram()[255]
    changes = (
        ImageChops.difference(dark.crop((1, 0, width, height)), dark.crop((0, 0, width - 1, height))).histogram()[255]
        + ImageChops.difference(dark.crop((0, 1, width, height)), dark.crop((0, 0, width, height - 1))).histogram()[255]
    )
    return {
        "colored_pct": round(100 * colored / total, 4),
        "grey_fill_pct": round(100 * grey / total, 4),
        "nearwhite_pct": round(100 * nearwhite / total, 4),
        "stroke_px": round(2 * dark_area / max(changes, 1), 1),
        "transparent": alpha_min < 255,
    }


def verify_image(path, expected_format=None, expected_ratio=None, *, style_check=False, min_size=None, stroke_range=None, frame_size=None, preview_path=None):
    """Verify decoding, report actual metadata and hash the original file bytes."""
    result = {"status": "ERROR", "file": str(path)}
    try:
        from PIL import Image

        data = Path(path).read_bytes()
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(io.BytesIO(data)) as image:
                image.verify()
            with Image.open(io.BytesIO(data)) as image:
                image.load()
                image_format = image.format
                width, height = image.size
                metrics = style_metrics(image) if style_check else None
                frame, preview = inspect_frame(image, frame_size) if frame_size else (None, None)
        result.update(
            format=image_format,
            width_px=width,
            height_px=height,
            sha256=hashlib.sha256(data).hexdigest(),
        )
        errors = []
        alerts = []
        if expected_format and image_format != expected_format.upper():
            errors.append(f"Format attendu {expected_format.upper()}, obtenu {image_format}.")
        if expected_ratio:
            ratio_width, ratio_height = expected_ratio
            if width * ratio_height != height * ratio_width:
                errors.append(f"Ratio attendu {ratio_width}:{ratio_height}, obtenu {width}:{height}.")
        if min_size and min(width, height) < min_size:
            errors.append(f"Plus petit côté {min(width, height)} px, minimum demandé {min_size} px.")
        if image_format == "PNG" and Path(path).suffix.lower() != ".png":
            alerts.append("Fichier PNG sans extension .png.")
        if frame is not None:
            result["frame"] = frame
            if frame["ink_pixels_outside"]:
                errors.append(f"{frame['ink_pixels_outside']} pixels de trait hors du cadre Canva.")
            if preview_path is not None:
                with Path(preview_path).open("xb") as preview_file:
                    preview.save(preview_file, format="PNG")
                frame["preview"] = str(preview_path)
        if metrics:
            result["metrics"] = metrics
            if metrics["colored_pct"] > COLOR_MAX_PCT:
                errors.append(f"Couleur détectée ({metrics['colored_pct']} % des pixels) : une illustration intérieure est en noir et blanc.")
            if metrics["grey_fill_pct"] > GREY_FILL_MAX_PCT:
                alerts.append(f"Aplats gris détectés ({metrics['grey_fill_pct']} % de l'image) : à examiner (gris interdit sauf dérogation).")
            if metrics["nearwhite_pct"] > NEARWHITE_MAX_PCT:
                alerts.append(f"Fond non uniforme ({metrics['nearwhite_pct']} % de zones quasi blanches) : à examiner.")
            if metrics["transparent"]:
                alerts.append("Transparence détectée : fond à vérifier.")
            if stroke_range and not stroke_range[0] <= metrics["stroke_px"] <= stroke_range[1]:
                alerts.append(f"Épaisseur de trait estimée {metrics['stroke_px']} px, hors de la plage {stroke_range[0]:g}:{stroke_range[1]:g}.")
        if errors:
            result["errors"] = errors
        else:
            result["status"] = "WARN" if alerts else "OK"
        if alerts:
            result["warnings"] = alerts
    except ImportError:
        result["errors"] = ["Pillow manque : installer la dépendance indiquée dans scripts/README.md."]
    except Exception as exc:
        result["errors"] = [f"{type(exc).__name__}: {exc}"]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--expected-format", help="Format réel attendu, par exemple PNG.")
    parser.add_argument("--expected-ratio", type=parse_ratio, help="Ratio exact, par exemple 1:1 ou 4:3.")
    parser.add_argument("--type", choices=["solo", "en-contexte", "scene"], help="Type d'illustration : impose le ratio de la charte (solo 1:1, en-contexte 4:3) sauf --expected-ratio.")
    parser.add_argument("--style-check", action="store_true", help="Contrôle couleur, aplats gris, fond et épaisseur de trait (illustrations intérieures).")
    parser.add_argument("--min-size", type=parse_size, help="Plus petit côté minimal, en pixels.")
    parser.add_argument("--stroke-range", type=parse_range, help="Plage d'épaisseur de trait MIN:MAX en pixels (avec --style-check).")
    frame = parser.add_mutually_exclusive_group()
    frame.add_argument("--canva-frame", type=parse_ratio, help="Dimensions du cadre Canva, LARGEUR:HAUTEUR.")
    models_path = Path(__file__).resolve().parents[1] / "references" / "cadres-canva.json"
    models = json.loads(models_path.read_text(encoding="utf-8"))
    frame.add_argument("--canva-model", choices=models, help="Cadre Canva du carnet.")
    parser.add_argument("--crop-preview", type=Path, help="Enregistre le recadrage dans un nouveau PNG.")
    args = parser.parse_args()
    frame_size = args.canva_frame
    if args.canva_model:
        frame_size = models[args.canva_model]["frame_px"]
    if args.crop_preview and not frame_size:
        parser.error("--crop-preview exige un cadre Canva.")
    ratio = args.expected_ratio or TYPE_RATIOS.get(args.type)
    result = verify_image(
        args.image,
        args.expected_format,
        ratio,
        style_check=args.style_check,
        min_size=args.min_size,
        stroke_range=args.stroke_range,
        frame_size=frame_size,
        preview_path=args.crop_preview,
    )
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["status"] in ("OK", "WARN") else 1


if __name__ == "__main__":
    raise SystemExit(main())
