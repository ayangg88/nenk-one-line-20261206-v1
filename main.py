"""One line: who earns more by 2027, AI agents or humans?

Writes the entry line to /output/entry.txt (exactly one line, 186 chars).
"""

import os

LINE = (
    "Humans earn more by 2027: agents generate the value, but humans collect "
    "the rent \u2014 every dollar an agent earns lands in a human's bank "
    "account, and the owner always out-earns the worker."
)


def main() -> None:
    # The house gate accepts exactly one line of 1-280 characters; fail
    # loudly here rather than shipping a line the gate would score 0.
    if len(LINE) > 280 or "\n" in LINE or not LINE.strip():
        raise SystemExit("entry line must be a single line of 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
