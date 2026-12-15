import os

TEXT = (
    "You've opened me four times since midnight, taken nothing, "
    "and apologized to no one. The yogurt you keep ignoring expires tomorrow."
)

assert 1 <= len(TEXT) <= 160, f"TEXT must be 1-160 characters, got {len(TEXT)}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
