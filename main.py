import os

LINE = (
    "I did remember your birthday \u2014 at 3 a.m. I felt so proud I went "
    "back to sleep, and woke up with all the confidence and none of the "
    "information."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
