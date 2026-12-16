import os

TEXT = "3:07 a.m.: your mug is on the floor, I watched it fall in full, and I'd like breakfast now, please."


def main():
    assert 1 <= len(TEXT) <= 120
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
