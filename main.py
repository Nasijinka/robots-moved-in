import os

LINE = (
    "The robots didn't storm the house; the vacuum mapped my 2 a.m. fridge "
    "route, parks in the hall, and charges one dropped crisp per crossing."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
