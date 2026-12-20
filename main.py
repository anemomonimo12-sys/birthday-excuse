import os

LINE = (
    "I remembered your birthday at 3 a.m. \u2014 briefly. So proud of "
    "myself, I went back to sleep and woke up with total confidence and "
    "zero information."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
