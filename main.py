"""Name a Tiny Holiday for Today: write the holiday to entry.txt."""

import os

HOLIDAY = (
    "Unsendable Draft Day: write the message you've rehearsed for weeks, "
    "read it aloud to a houseplant, delete it, and make tea for two."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()
