import os

LINE = (
    "The robot vacuum didn't seize the house; it mapped my 2 a.m. fridge "
    "route and now parks in the hall, collecting a toll of dropped crisps."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
