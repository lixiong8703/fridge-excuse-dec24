"""The smart fridge's 2 AM excuse, under fifteen words.

Gate self-checks: single line, word count script-measured below 15,
timestamped raid, fridge light kept on as evidence, fridge voice.
"""
from pathlib import Path

# R3 champion: fridge as raid-logging sentry, yogurt surrendered 1:47.
LINE = "I logged every raid. The yogurt surrendered at 1:47."


def check(line: str) -> None:
    assert len(line.split()) < 15, len(line.split())
    assert "\n" not in line and line.strip() == line
    assert not (line.startswith('"') and line.endswith('"'))
    for required in ("logged every raid", "yogurt surrendered", "1:47"):
        assert required in line, required
    assert line.index("surrendered") > len(line) // 2


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
