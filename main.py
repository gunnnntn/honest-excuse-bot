import os

LINE = (
    "Sorry, I opened it at 9, panicked at how much was left, and spent "
    "the afternoon color-coding the spreadsheet tabs instead of filling them in."
)


def main():
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-empty line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
