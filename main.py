"""Smart fridge group-chat line: the egg tray resigns as screensaver."""
import os

ENTRY = "Family group chat: fourth 2 AM opening, and the egg tray has voted — it's tired of being your screensaver."


def main():
    assert 1 <= len(ENTRY) <= 180
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
