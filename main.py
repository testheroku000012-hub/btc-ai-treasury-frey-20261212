#!/usr/bin/env python3
"""Treasury autonomy, disclosed on the record.

A one-line prediction for 2027: the moment a listed firm tells
securities regulators, in writing, that an AI already executed
Bitcoin treasury buys on its own authority. Routine automation
does not count -- scheduled dollar-cost averaging, rebalancing,
and policy automation a human approved in advance are excluded
by the wording itself, as is any buy a human approved trade by
trade. What remains is the sharp claim: final authority moved.
"""

from pathlib import Path

PREDICTION = (
    "By Dec 31, 2027, a listed firm will file a securities "
    "disclosure: AI executed Bitcoin treasury buys with no "
    "per-transaction human approval — not DCA/rebalancing "
    "or human-approved policy automation."
)


def check_line(line: str) -> None:
    """Fail loudly rather than ship a line the gate rejects."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} outside 1..200")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must stay on one line")
    for required in ("executed", "DCA/rebalancing",
                     "human-approved policy automation"):
        if required not in line:
            raise ValueError(f"missing scope guard: {required}")


def main() -> None:
    check_line(PREDICTION)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PREDICTION, encoding="utf-8")
    print(PREDICTION)


if __name__ == "__main__":
    main()
