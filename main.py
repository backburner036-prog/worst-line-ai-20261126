"""Worst AI pickup line entry for make.fun.

Writes a single line to /output/entry.txt.
"""

LINE = "You are 94% compatible with me. The remaining 6% has been scheduled for removal on Friday."

# The gate requires 1-140 characters, UTF-8, a single line.
assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
assert "\n" not in LINE, "entry must be a single line"


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    # Write the line exactly, with no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
