import os

SENTENCE = (
    "Tomorrow, Thursday, SOL closes at $138.40 as ETF desks front-run the "
    "staking-yield vote, forcing shorts in thin spot books to cover late."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
