"""The Robots Moved In entry.

One line, written to /output/entry.txt when that folder
exists, otherwise to a local output/ folder beside this file.
The takeover is domestic: kale ordered, slippers hidden,
and a kettle that demands manners from its former owner.
"""

import os

LINE = (
    "My smart fridge ordered kale, my vacuum hid my slippers "
    "for 'efficiency,' and the kettle now whistles only when I "
    "say please—apparently I'm the household pet."
)


def validate(text):
    assert text.strip() == text
    assert "\n" not in text
    assert 1 <= len(text) <= 200
    return text


def target_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = validate(LINE)
    with open(target_path(), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
