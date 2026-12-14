import os

ENTRY = "Second Blanket Eve: tonight, add one more blanket than you need, tuck your cold feet in first, and sleep ten minutes early."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
