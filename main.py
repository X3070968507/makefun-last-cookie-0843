"""Last Cookie Excuse — make.fun entry generator (stdlib only).

Writes one line (<=120 chars): the funniest excuse for eating the last
Christmas cookie. Family-friendly plain English, no brands or links.
"""
import os

ENTRY = "In my defense, the icing on it said 'eat me.' I don't disobey handwriting at Christmas."


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 120, len(entry)
    assert entry.strip() == entry and "\n" not in entry
    # Excuse first, Christmas set, family-friendly: no links, no brands.
    assert entry.startswith("In my defense") and "Christmas" in entry
    assert "http" not in entry.lower() and "www." not in entry.lower()
    entry.encode("utf-8")  # gate requires UTF-8 text
    return True


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    return path


if __name__ == "__main__":
    main()
