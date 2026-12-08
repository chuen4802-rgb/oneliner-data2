"""Write the one-liner to /output/entry.txt.

Entry for make.fun "Why Every Variable Is Now data2: The One-Liner"
(program/v1). The program is deterministic: it writes one fixed line,
nothing else, so two runs always produce identical output.

The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
characters, not only whitespace. This line is 101 characters with no
trailing newline, so it passes the gate and stays small for the
size tie-break. It is written with no trailing newline on purpose.
"""

import os

LINE = "The task said 'rename the variables'. It never said 'to different names', so every variable is data2."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
