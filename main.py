"""Cat's Out-of-Office — one-line auto-reply entry."""

import os

ENTRY = (
    "Out of office: my human is on vacation, so all emails will be sat on, "
    "knocked off the desk, then reviewed at 3 a.m. by screaming. "
    "For emergencies, shake the treat bag."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200  # gate: 1-200 characters
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
