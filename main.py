"""Guilty toaster's first-person excuse blaming Dave's habits for charred breakfast toast."""

import os

ENTRY_TEXT = (
    "You cranked my dial to 6, ignored my crumb tray 412 days, and scrolled in "
    "bed at 7:14 AM—Dave, I didn't burn your toast, I gave breakfast a Viking funeral."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
