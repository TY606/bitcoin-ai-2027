"""One line for 2027: print the line, then save it."""
import os

ENTRY = (
    "In 2027 Bitcoin is the savings account and AI is the intern "
    "who finally learned to ask before spending it."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
