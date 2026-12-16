import os

TEXT = (
    "3:12 a.m. I sat on your chest and counted 214 of your breaths. "
    "You owe me for all of them. Pay in chicken."
)


def main():
    assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
