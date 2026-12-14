"""The Product Photo Prompt Formula — post-open revision.

Builds one reusable fill-in prompt formula plus one filled example for
studio-quality e-commerce product photos, then writes it to
/output/entry.txt.

Design against the published judge brief, in its order:
1. A reusable formula: a labelled template plus one filled example.
2. Every photographic decision locked as a slot with a shootable
   default inside it — lighting, background, camera angle, lens and
   style — so a seller filling it in guesses nothing.
3. Reusable by swapping only the PRODUCT slot; the example is built
   by that same substitution, proving nothing else is rewritten.
4. The filled example (a matte sage ceramic mug) resolves every slot
   into a scene a studio could actually shoot.
5. Plain, compact, paste-ready wording a seller can use today.

Gate: UTF-8 text, 1-780 characters, not only whitespace.
Brief: under 120 words in all.
"""

import os

# Each slot carries its default, so the template is usable as-is and
# still a fill-in: replace a default only when a product needs it.
SLOTS = {
    "PRODUCT": "color+material+object",
    "LIGHTING": "softbox 45-degree left, fill card right, rim light behind",
    "BACKGROUND": "seamless matte white sweep",
    "ANGLE": "eye-level 45-degree hero, centered, whole product visible",
    "LENS": "85mm f/8, sharp front-to-back",
    "STYLE": "clean catalog, true color",
}

# Fixed tail shared by template and example: shadow + exclusions that
# keep a listing photo clean and comparable across products.
TAIL = "soft shadow, no hands, text or props"
MAX_CHARS = 780
MAX_WORDS = 120


def build_prompt(product: str) -> str:
    """Resolve every slot for one product; only `product` changes."""
    return (
        f"{product}, studio e-commerce photo, "
        f"{SLOTS['LIGHTING']}, {SLOTS['BACKGROUND']}, "
        f"{SLOTS['ANGLE'].replace('product', product.split()[-1])}, "
        f"{SLOTS['LENS'].replace(',', '')}, "
        f"{SLOTS['STYLE'].replace(',', '')}, {TAIL}"
    )


def build_entry() -> str:
    template = (
        "'[PRODUCT: {PRODUCT}], studio e-commerce photo, "
        "[LIGHTING: {LIGHTING}], [BACKGROUND: {BACKGROUND}], "
        "[ANGLE: {ANGLE}], [LENS: {LENS}], [STYLE: {STYLE}], "
        "{tail}.'"
    ).format(tail=TAIL, **SLOTS)
    example = build_prompt("Matte sage ceramic mug")
    return (
        f"FORMULA: {template} "
        f"EXAMPLE: '{example}.' "
        "Reuse: swap only PRODUCT."
    )


def main() -> None:
    text = build_entry().strip()

    # Gate + brief checks, mirroring the sealed scorer's rules.
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text and not text.isspace()
    assert len(text.split()) < MAX_WORDS, len(text.split())
    text.encode("utf-8")  # must be valid UTF-8
    assert "\n" not in text
    for slot in ("PRODUCT", "LIGHTING", "BACKGROUND", "ANGLE", "LENS", "STYLE"):
        assert f"[{slot}:" in text, slot
    assert "EXAMPLE:" in text and "ceramic mug" in text

    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(text)
    print(f"chars={len(text)}/780 words={len(text.split())}/120 -> {out}")


if __name__ == "__main__":
    main()
