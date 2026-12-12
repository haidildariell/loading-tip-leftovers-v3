"""Loading screen tip for real life entry.

Writes the one-line tip to entry.txt (in /output when available,
otherwise the current directory) and prints it to stdout.
"""

import os

ENTRY = "Tip: label the leftovers with a date, or Friday-you will play archaeologist with a fork."


def write_entry():
    """Write ENTRY to the best available output directory."""
    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return path


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
