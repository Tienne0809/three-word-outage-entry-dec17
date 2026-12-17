"""Three-word production outage alert, with the truth in parentheses."""

import os

ALERT = "Nobody touched anything."
TRUTH = (
    "(Production is down, the status page is glowing green, "
    "and the deploy log has entered witness protection.)"
)


def main() -> None:
    line = f"{ALERT} {TRUTH}"
    assert len(ALERT.rstrip(".").split()) == 3
    assert 1 <= len(line) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
