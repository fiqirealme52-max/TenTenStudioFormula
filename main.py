#!/usr/bin/env python3
"""Emit the product-photo prompt formula as plain text."""

import os
import sys

LINES = (
    "TEMPLATE: E-commerce studio photo of [PRODUCT, colour/finish], centred, "
    "80% of 1:1 frame, seamless warm-white #FBF8F1 background. "
    "Three-quarter camera angle 15\u00b0 above eye level, 85mm lens f/8. "
    "Lighting: softbox 45\u00b0 left, bounce right, rim behind, 3:1 "
    "key-to-fill; contact shadow falling right. Style: photoreal "
    "catalogue, true colour, crisp text, undistorted. No props, hands, "
    "reflections, clutter.",
    "EXAMPLE: Glossy cherry-red alarm clock, cream dial, hands 10:10, "
    "chrome bells and metal feet, 80% of 1:1 frame on #FBF8F1, "
    "three-quarter 15\u00b0 above eye level, 85mm f/8, softbox 45\u00b0 left, "
    "bounce right, rim behind, shadow right, photoreal catalogue, "
    "true red, crisp numerals, no props/clutter.",
    "REUSE: Swap only bracketed product words; keep locked numbers "
    "on any product.",
)

ENTRY = "\n".join(LINES) + "\n"


def emit(text):
    targets = ("/output/entry.txt", os.path.join(os.getcwd(), "entry.txt"))
    for target in targets:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text)
            return target
        except OSError:
            continue
    return None


def main():
    emit(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
