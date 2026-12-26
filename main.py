import os

LINE = (
    "Thinly mayo the outsides of two 1/2-inch sourdough slices, fill with "
    "60g grated sharp cheddar-Gruyère, start in a cold dry pan on "
    "medium-low, cover 5 min, flip 3 min till deep-golden, rest 1 min."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
