"""The Daily Solana Research Formula entry: write the entry text to /output/entry.txt (and print it)."""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    """Read the entry text next to this file and write it to /output/entry.txt."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    assert len(text) >= 1, "entry.txt must not be empty"
    assert len(text) <= 4000, f"entry must be <=4000 chars, got {len(text)}"
    assert len(text.splitlines()) >= 5, "formula must have at least 5 lines"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_path = os.path.join(HERE, "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    # v2: verify the write round-trips byte for byte (deterministic output).
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == text, "round-trip check failed: written bytes differ"
    print(text)
    print(f"wrote {len(text)} chars to {out_path} (verified)")


if __name__ == "__main__":
    main()
