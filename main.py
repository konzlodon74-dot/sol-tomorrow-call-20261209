import os

SENTENCE = (
    "Tomorrow, Thursday, SOL closes exactly at $138.40 as ETF desks "
    "front-run the staking-yield vote and squeeze late shorts in thin books."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
