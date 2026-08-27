#!/usr/bin/env python3
"""Look up a BIN/IIN (or a full card number) in the local bins.db.

Usage:
    ./lookup.py 411111
    ./lookup.py 4111111111111111
"""

import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(__file__).parent / "bins.db"


def lookup(conn, digits):
    """Try longest-prefix match first, since BIN lengths vary (6-8 digits)."""
    for length in (8, 7, 6):
        prefix = digits[:length]
        if len(prefix) < length:
            continue
        row = conn.execute(
            "SELECT * FROM bins WHERE bin = ?", (prefix,)
        ).fetchone()
        if row:
            return row
    return None


def main():
    if len(sys.argv) != 2:
        sys.exit(f"usage: {sys.argv[0]} <bin-or-card-number>")

    digits = "".join(c for c in sys.argv[1] if c.isdigit())
    if len(digits) < 6:
        sys.exit("need at least 6 digits")

    if not DB_PATH.exists():
        sys.exit("bins.db not found -- run ./import.py first")

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    row = lookup(conn, digits)
    if not row:
        print(f"no match for {digits[:8]}")
        sys.exit(1)

    for key in row.keys():
        val = row[key]
        if val:
            print(f"{key:>14}: {val}")


if __name__ == "__main__":
    main()
