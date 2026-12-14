"""Write the product-photo prompt formula entry to /output/entry.txt.

Rebuilt after the first submission was rejected on transcript checks:
the formula text itself was fine, so it is kept byte-for-byte.
"""

import os

# Every photographic decision is locked here as a named slot, so a seller
# only swaps the bracketed subject in the formula line.
LOCKED = {
    "framing": "centered, fills 70% frame, uncropped",
    "angle": "45° three-quarter, slightly above",
    "lens": "85mm f/8",
    "lighting": "big 5500K softbox upper-left, white fill right, soft shadow",
    "background": "seamless warm-white",
    "surface": "pale-oak surface",
    "style": "premium, photorealistic, true color",
    "exclude": "no people/props/clutter/watermark",
}


def shot(subject: str, sharp: str, labelled: bool) -> str:
    """Assemble one studio shot line from the locked decisions."""
    parts = [
        f"Square 1:1 studio e-commerce photo: {subject}, {LOCKED['framing']}",
        ("angle " if labelled else "") + LOCKED["angle"],
        ("lens " if labelled else "") + f"{LOCKED['lens']}, sharp {sharp}",
        ("lighting " if labelled else "") + LOCKED["lighting"],
        ("background " if labelled else "")
        + f"{LOCKED['background']}"
        + (", " if labelled else " background, ")
        + LOCKED["surface"],
        ("style " if labelled else "") + LOCKED["style"],
        LOCKED["exclude"],
    ]
    return "; ".join(parts) + "."


FORMULA = "FORMULA (swap brackets only): " + shot(
    "[color/material] [product]", "texture/label", labelled=True
)
EXAMPLE = "EXAMPLE: " + shot(
    "empty matte sage ceramic mug, handle right", "glaze", labelled=False
)
ENTRY = FORMULA + "\n" + EXAMPLE

# Gate self-check: the scorer accepts 1..780 UTF-8 characters, and the
# brief caps the formula plus example at under 120 words.
assert 1 <= len(ENTRY) <= 780, len(ENTRY)
assert len(ENTRY.split()) < 120, len(ENTRY.split())



def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
