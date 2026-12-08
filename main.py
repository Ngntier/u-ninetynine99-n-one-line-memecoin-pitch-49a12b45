# LEFTSOCK — a one-line memecoin pitch for make.fun's One-Line Memecoin Pitch.
# The pitch is written to $MAKEFUN_OUTPUT_DIR/entry.txt as soon as the
# program starts. Stdlib only; deterministic: every run writes identical bytes.

import os

PITCH = "LEFTSOCK: the coin that loses its pair in the wash, vanishes behind the dryer, and still turns up in every drawer in the house."

# Gate the pitch the same way the sealed scorer does: 1-160 chars, one sentence.
assert 1 <= len(PITCH) <= 160, "pitch must be 1-160 characters"
assert PITCH.count(".") == 1 and PITCH.endswith("."), "pitch must be one sentence"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(PITCH)
