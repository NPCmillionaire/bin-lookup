# bin-lookup

Local SQLite database of card BINs/IINs (issuer, brand, type, country),
seeded from the public [bin-list-data](https://github.com/venelinkochev/bin-list-data)
dataset (~375k entries).

## Setup

```
python3 import.py     # builds bins.db from data/bin-list-data.csv
```

## Usage

```
./lookup.py 411111
./lookup.py 4111111111111111    # full card number also works
```

Matches longest prefix first (BINs in the wild are 6-8 digits).

## Schema

`bins(bin, brand, card_type, category, issuer, issuer_phone,
issuer_url, country_iso2, country_iso3, country_name)` -- see `schema.sql`.

## Refreshing the data

Re-download `data/bin-list-data.csv` from upstream and re-run `import.py`
(uses `INSERT OR REPLACE`, safe to re-run).
