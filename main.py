"""Writes the product-photo prompt formula entry text to /output/entry.txt."""

import os

FORMULA = (
    "FORMULA\u2014swap only [PRODUCT]+[COLOR]: Studio e-commerce photo of "
    "[PRODUCT], [COLOR], centered, fills 75% frame. "
    "1 Lighting: two 5600K softboxes at 10 & 2 o'clock, 45\u00b0, gray-card "
    "white balance, white bounce below, soft shadow. "
    "2 Background: seamless matte white cyclorama, no horizon/props. "
    "3 Angle: 30\u00b0 three-quarter, camera 15\u00b0 above. "
    "4 Lens: 85mm, f/8, ISO 100, tack-sharp, true color, label text verbatim. "
    "5 Style: photoreal clean catalog; no hands, reflections, extras.\n"
    "EXAMPLE: matte sage ceramic mug centered 75%, 5600K softboxes 10/2, "
    "white cyclorama, 30\u00b0 view 15\u00b0 above, 85mm f/8, clean catalog, "
    "handle right, soft shadow left."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    print(f"chars={len(FORMULA)} words={len(FORMULA.split())}")


if __name__ == "__main__":
    main()
