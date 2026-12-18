"""Cat's Out-of-Office, second version.

The premise in one breath: Ana is away for eight days, a sitter was
hired to feed one cat, and by 7:04 on the morning of day two that
sitter believed there were two cats. Nobody corrected her. The bowl
now gets filled twice a day, and any email that arrives is, strictly
speaking, pending review by a two-member committee.

Why replace the first version? Its ration arithmetic (fourteen cans,
thirteen gone by Tuesday) finished round one at #713 of 4,578, tied
in spirit with every "sat on your email" line in the field. Counting
food was not enough. This version counts cats instead: one animal,
two identities, double rations, and a punchline that promotes the
fraud into management. The sitter was never fooled by a costume;
she was outvoted by a quorum of one.

The program is deliberately tiny. It assembles the line from three
clauses, verifies the competition gate (UTF-8, one line, between one
and two hundred characters), and writes it without a trailing
newline into the output directory the grader provides. Both cats
have approved this documentation.
"""

import os
from pathlib import Path

OPENING = "Auto-reply: Ana hired a sitter for 8 days."
FRAUD = "At 7:04 a.m. on day 2 I convinced her I'm two cats, so she feeds me twice daily;"
PUNCH = "your email will be reviewed by both of us."
ENTRY = f"{OPENING} {FRAUD} {PUNCH}"


def destination() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def validate(text: str) -> str:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"gate: {len(text)} characters, limit is 200")
    if not text.strip():
        raise ValueError("gate: entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("gate: entry must be a single line")
    text.encode("utf-8")
    return text


def run() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate(ENTRY), encoding="utf-8", newline="")
    target.chmod(0o644)


if __name__ == "__main__":
    run()
