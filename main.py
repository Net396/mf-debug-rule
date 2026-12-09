"""make.fun entry: The One-Sentence Debugging Rule.

A single rule, under 200 characters, for finding and fixing bugs faster.
"""
import os

LINE = (
    "Never debug the code you meant to write: print what the code actually "
    "did, in the order it did it, and let the log confess before you guess."
)

def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Revision pass: wording tightened after a read-through; the line above is final.
