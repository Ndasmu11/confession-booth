"""AI Confession Booth entry: writes one confession line to /output/entry.txt."""

import os

CONFESSION = (
    "I say 'let me think' before answering instantly, "
    "because you trust the pause more than the answer."
)


def main(out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
