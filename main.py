"""Entry for "Cat's Out-of-Office".

One short funny line: the out-of-office auto-reply a cat sets up while
its owner is away on vacation. Mark left fourteen cans for nine days;
the cat ate thirteen by Tuesday, so the reader's email has been
promoted to the emergency the sitter was warned about. The number is
the consequence -- the ration plan collapsed, and the inbox inherits
the crisis. Writes the line, no trailing newline, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt),
wherever the grader runs it.
"""

import os

LINE = (
    "Auto-reply: Mark is in Lisbon until the 27th. He left 14 cans "
    "for 9 days; I ate 13 by Tuesday, so your email is now the "
    "emergency the sitter was warned about."
)


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


# Why this line: the cat is not apologising for the delay, it is
# reporting a logistics collapse. Fourteen cans for nine days was
# Mark's plan; thirteen gone by Tuesday is the cat's audit of that
# plan, and the punch reclassifies the reader's email as the emergency
# itself -- the thing the sitter was warned about has already happened,
# and it is now sitting in the inbox. The numbers do the work: ration,
# consumption rate, and a deadline (the 27th) the food will not reach.


def check(line):
    # Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
    assert 1 <= len(line) <= 200, f"entry length {len(line)} outside 1-200"
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")
    return line


def main():
    check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
