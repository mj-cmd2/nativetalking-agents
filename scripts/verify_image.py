#!/usr/bin/env python3
"""Inspect an image without changing it; emit JSON and a meaningful exit code."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import warnings


def parse_ratio(value):
    try:
        width, height = (int(part) for part in value.split(":"))
        if width <= 0 or height <= 0:
            raise ValueError
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Le ratio doit être positif, par exemple 4:3.") from exc
    return width, height


def verify_image(path, expected_format=None, expected_ratio=None):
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
        result.update(
            format=image_format,
            width_px=width,
            height_px=height,
            sha256=hashlib.sha256(data).hexdigest(),
        )
        errors = []
        if expected_format and image_format != expected_format.upper():
            errors.append(f"Format attendu {expected_format.upper()}, obtenu {image_format}.")
        if expected_ratio:
            ratio_width, ratio_height = expected_ratio
            if width * ratio_height != height * ratio_width:
                errors.append(f"Ratio attendu {ratio_width}:{ratio_height}, obtenu {width}:{height}.")
        if errors:
            result["errors"] = errors
        else:
            result["status"] = "OK"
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
    args = parser.parse_args()
    result = verify_image(args.image, args.expected_format, args.expected_ratio)
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["status"] == "OK" else 1


if __name__ == "__main__":
    raise SystemExit(main())
