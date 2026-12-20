import os

LINE = "5 stars: it has woken me at 6:00 for 214 days straight, and I have hated it with my whole heart every single one - would buy again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
