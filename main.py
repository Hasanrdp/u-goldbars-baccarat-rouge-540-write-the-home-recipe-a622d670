#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe -- entry program.

Writes one DIY recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
for a local trial). Pure stdlib, deterministic: the same text every run,
checked against its pinned sha256 and character count before writing.
"""

import hashlib
import os
import sys

RECIPE = """Baccarat Rouge 540 at Home -- an original inspired-by EDP, not the commercial formula. Makes one 10 mL bottle.

CONCENTRATE (40 drops = 2 mL): saffron absolute 2 drops; jasmine absolute 6; amberwood 6; ambergris accord (ambrette seed) 4; fir balsam 6; cedarwood Virginia 5; ambroxan 10% solution 6; oakmoss absolute 2 (keep low -- IFRA-limited); ethyl maltol 10% 3, for sugar-cane sweetness. Buy materials from a perfumery supplier (Perfumer's Apprentice, Pell Wall).

METHOD: Drip them into a 10 mL dark-glass bottle in order -- saffron and jasmine first, then the amber heart, then the balsam base -- swirling after each addition. Top up with 8 mL perfumer's alcohol (96%) for a 20% EDP. Cap, shake, label with the date.

MACERATE: 4-6 weeks in a cool, dark place, shaking once a week. Ready when a blotter smells dry, sweet and woody, no sharp alcohol edge.

WEAR & STORE: 1-2 sprays on pulse points; it blooms warm, lasts all day. Keep it dark, cool, tightly capped; best within 12 months."""

# Pinned by the local trial run: 993 chars, 993 bytes, sha256 f80b7b64...
EXPECTED_SHA256 = "f80b7b64f759181e4ca9b113ea77c5906a4749dfbb7947e4f7034ace238f3e66"
EXPECTED_CHARS = 993


def main() -> int:
    text = RECIPE
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"entry is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry must not be blank or padded with whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256 or len(text) != EXPECTED_CHARS:
        print(f"output mismatch: sha256={digest} chars={len(text)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(data)} bytes, sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
