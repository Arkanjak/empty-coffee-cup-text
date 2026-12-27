import os

LINE = (
    "no rush btw. just your mug, empty since 9am, holding air and "
    "resentment at 3pm. refill me and i won't tell anyone about "
    "your 2pm nap."
)
assert 1 <= len(LINE) <= 160


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
