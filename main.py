"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA (swap brackets only): Square 1:1 studio e-commerce photo: "
    "[color/material] [product], centered, fills 70% frame, uncropped; "
    "angle 45° three-quarter, slightly above; lens 85mm f/8, sharp "
    "texture/label; lighting big 5500K softbox upper-left, white fill "
    "right, soft shadow; background seamless warm-white, pale-oak surface; "
    "style premium, photorealistic, true color; "
    "no people/props/clutter/watermark.\n"
    "EXAMPLE: Square 1:1 studio e-commerce photo: empty matte sage ceramic "
    "mug, handle right, centered, fills 70% frame, uncropped; 45° "
    "three-quarter, slightly above; 85mm f/8, sharp glaze; big 5500K "
    "softbox upper-left, white fill right, soft shadow; seamless warm-white "
    "background, pale-oak surface; premium, photorealistic, true color; "
    "no people/props/clutter/watermark."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
