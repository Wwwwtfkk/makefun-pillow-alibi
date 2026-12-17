"""The Pillow's Alibi: one line to /output/entry.txt."""
import os

# Pillow's defence: jealous of the phone, not guilty of the lateness.
LINE = (
    "I didn't make you late; I held your dreams hostage because "
    "you keep abandoning me for a glowing rectangle."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
