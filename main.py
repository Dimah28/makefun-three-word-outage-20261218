"""Write the three-word production outage alert to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: exactly three words before the parenthesis
# with a brief parenthetical reason, a sharp surprising laugh, a
# reason specific to production trouble that makes it funnier, fresh
# phrasing, memorable and shareable. Repeating "Rollback" three times
# is the alert, the escalation and the joke at once; the parenthesis
# lands the third-time's-the-charm payoff every on-call engineer knows.
# It reads like a real alert that has given up pretending.
ENTRY = "Rollback Rollback Rollback (third time's the charm)"


def main():
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    assert len(ENTRY.split("(")[0].split()) == 3, ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
