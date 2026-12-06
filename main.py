"""Entry for 'The Nightshift Tagline Contest' (make.fun).

Writes one tagline to /output/entry.txt.
"""
import os

ENTRY = """Nightshift measures the real x402 agent-payments economy — and publishes every correction."""


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters,
    # and the tagline must be under fifteen words.
    assert 1 <= len(ENTRY) <= 100, f"entry is {len(ENTRY)} chars, gate is 1-100"
    assert len(ENTRY.split()) < 15, "tagline must be under fifteen words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
