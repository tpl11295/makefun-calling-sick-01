"""One Line: The Funniest Excuse for Calling in Sick — make.fun entry.

Writes one line — a sick-day excuse built on a body-wide vote — to
/output/entry.txt. The line must be 1-160 UTF-8 characters (gate).
"""

import os

LINE = "My body held a vote this morning: throat yes, back yes, knee yes. Unanimous. I'm not coming in — I wasn't even invited to the meeting."
# 134 chars: one line, one pass, personified-body vote (escalation + punchline).


def main() -> None:
    if not (1 <= len(LINE) <= 160):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-160")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    if "vote" not in LINE or not LINE.endswith("."):
        raise SystemExit("line must keep the body-vote mechanism and end on the punchline")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
