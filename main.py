import os

ENTRY = (
    "Three weeks holding your crooked star straight, tinsel itching my branches, "
    "ornaments the cat tests for gravity, water bowl empty — and at 6 a.m. you "
    "thank Santa. He gets cookies; I get January."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
