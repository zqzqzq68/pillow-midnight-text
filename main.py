import os


LINE = (
    "We need to talk: you only cuddle me when you're sad, "
    "drool on me nightly, and flip me the second I get warm."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
