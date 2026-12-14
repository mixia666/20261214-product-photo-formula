"""Write one product-photo prompt formula to /output/entry.txt.

A fill-in template plus one filled example, under 120 words and the
780-character gate. Deterministic, standard library only.
"""

import os

MAX_CHARS = 780
MAX_WORDS = 119

ENTRY = (
    "FORMULA: Studio e-commerce photo of [product + material + exact color], "
    "[45-degree hero/front/top-down] angle, centered on [seamless backdrop color] "
    "over [surface], large softbox key light camera-left, white fill card right, "
    "soft shadow beneath, 85mm lens, f/8, label tack-sharp, true color, 15% margin, "
    "4:5. No hands, props, added text, glare, warped edges.\n"
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, 45-degree hero "
    "angle, centered on warm-white seamless backdrop over pale oak, large softbox "
    "key light camera-left, white fill card right, soft shadow beneath, 85mm lens, "
    "f/8, glaze texture tack-sharp, true color, 15% margin, 4:5. No hands, props, "
    "added text, glare, warped edges.\n"
)


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be under 120 words, got %d" % len(text.split()))
    # Both halves must survive any edit: a formula with no filled
    # example (or the reverse) is not what the sponsor asked for.
    if not text.startswith("FORMULA:") or "\nEXAMPLE:" not in text:
        raise ValueError("entry needs a FORMULA line and an EXAMPLE line")
    for slot in ("softbox", "85mm", "f/8", "4:5"):
        if text.count(slot) != 2:
            raise ValueError("slot %r must appear in formula and example" % slot)
    text.encode("utf-8")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
