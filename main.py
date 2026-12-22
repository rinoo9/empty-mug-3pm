import os

TEXT = (
    "3 PM. Dimas refilled his mug, saw my ring, and whispered "
    "'stay strong.' I am a mug, not a soldier. Refill me in five "
    "minutes or I defect to his desk for good."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
