import os

LINE = "Two stars: 2026 had a great premise — me finally getting my life together — but the lead blew the budget on takeout and called it character development."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
