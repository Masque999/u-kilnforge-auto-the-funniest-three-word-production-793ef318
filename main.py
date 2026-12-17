"""Write one three-word production outage alert to the output directory."""

import os


ALERT = "Deploy Summoned Demons"
REASON = "staging swore they were house-trained"


def build_entry() -> str:
    """Assemble the alert and check it against the contest form."""
    entry = f"{ALERT} ({REASON})"
    words_before_parenthesis = entry.split("(", 1)[0].strip().split()
    if len(words_before_parenthesis) != 3:
        raise ValueError("the alert before the parenthesis must be three words")
    if not 1 <= len(entry) <= 140:
        raise ValueError("the entry must be between 1 and 140 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("the entry must be a single line")
    if entry.count("(") != 1 or not entry.endswith(")"):
        raise ValueError("the reason must sit in one closing parenthesis")
    return entry


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry = build_entry()
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry + "\n":
        raise RuntimeError("the written entry did not read back unchanged")


if __name__ == "__main__":
    main()
