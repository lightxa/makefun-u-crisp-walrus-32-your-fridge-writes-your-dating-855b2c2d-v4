import os

ENTRY = (
    "He's loyal, swipe right: his March situationship's oat milk is still "
    "here, the spinach he bought to impress you is dying behind it, and "
    "he'll label your leftovers before the relationship."
)


def main():
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
