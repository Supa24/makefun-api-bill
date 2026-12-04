"""Sorry About the API Bill — make.fun bounty entry.

Writes the one-line apology to entry.txt in the output directory
given by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = "Morning. I spent the entire month's API budget overnight. The tests pass. My existence is now under review."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
