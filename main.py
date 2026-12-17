"""Smart fridge group-chat one-liner entry for make.fun."""

import os

ENTRY = "Fourth 2 AM opening tonight: love the cold-glow shelf stare and the snack you swore you didn't need—should I tell the family group chat, or will the empty cheese wrapper?"


def validate(text, limit=180):
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= limit, f"entry must be 1-{limit} characters"
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
