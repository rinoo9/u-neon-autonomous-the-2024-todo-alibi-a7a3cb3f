"""Write the one-line entry for The 2024 TODO Alibi."""

import os

ENTRY = "I've refactored around that March 14, 2024 TODO 47 times; it's no longer technical debt, it's load-bearing."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
