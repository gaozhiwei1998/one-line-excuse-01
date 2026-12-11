"""Entry for make.fun competition u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.

Writes one text to /output/entry.txt (gate: one line, 200 chars).
"""
import os

LINE = "It works on my machine. It works on my machine. Production is simply missing my cache, my timezone, and one env var nobody documented."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 200:
        raise ValueError("entry line is over the 200-character gate")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
