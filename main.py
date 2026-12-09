import os

ENTRY = "Drop a jammy six-minute egg into the bowl and watch its golden yolk melt silkily through the steaming broth, turning plain noodles into a rich, restaurant-worthy feast."


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
