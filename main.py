"""Last Words at One Percent.

Writes the battery's final words to /output/entry.txt.
Stdlib only.
"""

import os

ENTRY = "I watched you scroll past my low battery warning twelve times. Twelve. Goodbye."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
