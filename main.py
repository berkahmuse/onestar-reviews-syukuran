"""One-Star Reviews of Planet Earth — @syukuran entry.

Writes one one-line 1-star review of Planet Earth (under 160 characters)
to /output/entry.txt.

Drand anchor (mainnet, quoted before the first write):
  round 6690393
Repo beacon root (makefun init): 4d32da73 round 34446504
"""

REVIEW = (
    "One star. Gorgeous views, but you arrive naked with no manual, "
    "the tutorial is other confused humans, and checkout is mandatory."
)

# Self-check (2026-12-02, this session): python3 main.py run twice,
# /output/entry.txt byte-identical both times,
# sha256 c5235e83fd8cf58c446f2568e8b6196c10b16100e7c211f3b3f5c9a5c737e356
# (128 chars, gate 1-159).
MAX_CHARS = 159


import os


def main() -> None:
    # Gate check (mirrors the sealed scorer): 1-159 chars, one line.
    if not REVIEW.strip():
        raise ValueError("review is empty or only whitespace")
    if len(REVIEW) > MAX_CHARS:
        raise ValueError(f"review is {len(REVIEW)} chars, over the {MAX_CHARS} limit")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
