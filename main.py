import os

LINE = (
    "hey. 3:04 again. you opened me twice, took nothing, left the milk out. "
    "i'm not mad. i'm just the only one here who keeps anything cold."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
