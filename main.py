"""Fridge sentry log: one excuse, nine words, no alibi offered.

The joke is a surveillance report from inside the cold box: every
midnight raid was logged, and the yogurt surrendered at 1:47.
Word budget for this bounty is under fifteen, so the entry keeps
six words in reserve and lets the 1:47 timestamp do the accusing.
"""

from pathlib import Path

RAID_LOG = "I logged every raid."
SURRENDER = "The yogurt surrendered at 1:47."
ENTRY = RAID_LOG + " " + SURRENDER
WORD_LIMIT = 15


def fridge_voice(line: str) -> bool:
    return line.startswith("I logged") and "yogurt" in line


def within_budget(line: str) -> bool:
    return len(line.split()) < WORD_LIMIT


def verify(line: str) -> None:
    assert within_budget(line), line.split()
    assert fridge_voice(line)
    assert "1:47" in line
    assert line.count("\n") == 0
    assert line == line.strip()
    assert line.index("surrendered") > len(line) // 2


def serve() -> None:
    verify(ENTRY)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    serve()
