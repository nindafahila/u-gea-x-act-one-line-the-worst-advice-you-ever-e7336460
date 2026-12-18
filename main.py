# The worst advice ever actually followed, in one line.
import os

LINE = (
    "Grandma swore butter fixes a burn, so I buttered my sunburn at "
    "the beach and spent the afternoon as a seagull buffet."
)


def main():
    # The grader reads entry.txt from the output directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


main()
