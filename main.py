import os

LINE = (
    "In 2027, AI agents will hold 1 million BTC, execute 51% of "
    "Bitcoin trades, and push BTC past $250,000 by December."
)


def main():
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
