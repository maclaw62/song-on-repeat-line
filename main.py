"""Print one line about the song on repeat in your headphones the longest."""

import os

LINE = "'All Star' has looped in my headphones so long, they filed for custody of my last three brain cells."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)  # custody hearing adjourned until the chorus ends


if __name__ == "__main__":
    main()
