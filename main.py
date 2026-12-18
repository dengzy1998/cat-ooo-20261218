"""Entry for "Cat's Out-of-Office" (v2).

One short funny line: the out-of-office auto-reply a cat sets up while
its owner is away on vacation. Ana hired a sitter for eight days; at
7:04 a.m. on day two the cat convinced her it is two cats, so she
feeds it twice daily, and the reader's email will be reviewed by both
of them. The number is the consequence -- one cat, two identities,
double rations -- and the punch turns the fraud into a committee.
Writes the line, no trailing newline, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt),
wherever the grader runs it.
"""

import os

LINE = (
    "Auto-reply: Ana hired a sitter for 8 days. At 7:04 a.m. on day 2 "
    "I convinced her I'm two cats, so she feeds me twice daily; your "
    "email will be reviewed by both of us."
)


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


# Why this line: v1's ration-collapse register (14 cans, 13 gone)
# landed at R1 #713 of 4,578, level with generic sat-on-it lines, so
# v2 changes mechanism entirely -- identity fraud against the sitter.
# Eight days is Ana's plan, day 2 at 7:04 a.m. is when the plan was
# renegotiated by the only party who was never consulted, and "both
# of us" reinterprets the doubled feeding as a doubled management:
# the reader's email is not delayed, it is under review by a
# committee of two cats who are the same cat. The sitter is not
# fooled by a disguise; she is outvoted by a quorum of one.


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
