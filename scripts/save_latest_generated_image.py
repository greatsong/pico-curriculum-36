#!/usr/bin/env python3
"""Copy the newest Codex-generated image into a curriculum asset path.

The built-in image tool saves files under ~/.codex/generated_images. This helper
keeps those originals in place and writes a project-local copy in the requested
format.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


CODEX_GENERATED = Path.home() / ".codex" / "generated_images"


def newest_generated_image() -> Path:
    candidates: list[Path] = []
    for suffix in ("*.png", "*.jpg", "*.jpeg", "*.webp", "*.gif"):
        candidates.extend(CODEX_GENERATED.glob(f"**/{suffix}"))
    if not candidates:
        raise SystemExit(f"No generated images found under {CODEX_GENERATED}")
    return max(candidates, key=lambda p: p.stat().st_mtime)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("target", help="Output file path, usually curriculum/lessons/images/NN-name.ext")
    parser.add_argument("--source", default="", help="Optional generated image path; defaults to newest")
    args = parser.parse_args()

    source = Path(args.source).expanduser() if args.source else newest_generated_image()
    target = Path(args.target)
    target.parent.mkdir(parents=True, exist_ok=True)

    with Image.open(source) as im:
        im = im.convert("RGB")
        suffix = target.suffix.lower()
        if suffix in {".jpg", ".jpeg"}:
            im.save(target, "JPEG", quality=92, optimize=True)
        elif suffix == ".gif":
            im.save(target, "GIF", save_all=True, duration=1000, loop=0)
        else:
            im.save(target, "PNG", optimize=True)

    print(f"{source} -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
