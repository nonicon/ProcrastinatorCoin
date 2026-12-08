"""Entry program for the ProcrastinatorCoin one-line memecoin pitch.

It writes the pitch to entry.txt inside the output directory.

Uses only the Python standard library. The output directory comes from the
OUTPUT_DIR environment variable when it is set (handy for local checks) and
falls back to /output, the directory the grader mounts. The program removes
only the files inside the output directory, never the directory itself.
"""

import os

ENTRY = (
    "PROCRASTINATOR \u2014 Our revolutionary utility roadmap will be "
    "formally unveiled tomorrow, or possibly next week, depending on "
    "how motivated we feel."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for child in os.listdir(path):
                os.remove(os.path.join(path, child))
            os.rmdir(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
