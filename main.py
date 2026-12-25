"""One line from your suitcase after the trip.

The line stacks three grievances only a suitcase can have, in deadpan
order: the baggage carousel it survived, the week left unopened by
the door, and the dirty socks still zipped inside it. The owner is
accused by name ("you left me"), and the socks land last as the twist.

Writes the entry line to /output/entry.txt when /output is available
(the grader), otherwise to ./output/entry.txt. The gate: UTF-8 text,
one line, 1-160 characters, not only white space.
"""

import os

ENTRY = (
    "I survived the carousel, then you left me by the door for a week, "
    "still zipped around your dirty socks."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
