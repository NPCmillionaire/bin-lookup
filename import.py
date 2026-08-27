#!/usr/bin/env python3
"""Import bin-list-data.csv into a local SQLite database."""

import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).parent
DB_PATH = ROOT / "bins.db"
CSV_PATH = ROOT / "data" / "bin-list-data.csv"
SCHEMA_PATH = ROOT / "schema.sql"


def main():
    if not CSV_PATH.exists():
        sys.exit(f"missing {CSV_PATH}")

    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA_PATH.read_text())

    rows = []
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append((
                row["BIN"].strip(),
                row["Brand"].strip() or None,
                row["Type"].strip() or None,
                row["Category"].strip() or None,
                row["Issuer"].strip() or None,
                row["IssuerPhone"].strip() or None,
                row["IssuerUrl"].strip() or None,
                row["isoCode2"].strip() or None,
                row["isoCode3"].strip() or None,
                row["CountryName"].strip() or None,
            ))

    conn.executemany(
        """INSERT OR REPLACE INTO bins
           (bin, brand, card_type, category, issuer, issuer_phone,
            issuer_url, country_iso2, country_iso3, country_name)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        rows,
    )
    conn.commit()

    count = conn.execute("SELECT COUNT(*) FROM bins").fetchone()[0]
    print(f"imported {len(rows)} rows, {count} in database")
    conn.close()


if __name__ == "__main__":
    main()
