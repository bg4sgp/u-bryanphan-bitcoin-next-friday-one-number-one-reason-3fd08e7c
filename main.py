import os

LINE = (
    "BTC ends Fri Dec 18 at $48,420: from $47,964 today, weekly options "
    "expiry pins it just above the $48,000 strike as dealers hedge "
    "thin year-end books."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
