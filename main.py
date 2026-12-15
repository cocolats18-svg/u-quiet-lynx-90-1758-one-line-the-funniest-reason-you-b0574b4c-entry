import os

LINE = (
    "Sorry I'm late: my toddler hid my keys inside the dog's toy, "
    "then charged me three grapes for a treasure map that was just a drawing of the dog."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
