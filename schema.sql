CREATE TABLE IF NOT EXISTS bins (
    bin TEXT PRIMARY KEY,
    brand TEXT,
    card_type TEXT,
    category TEXT,
    issuer TEXT,
    issuer_phone TEXT,
    issuer_url TEXT,
    country_iso2 TEXT,
    country_iso3 TEXT,
    country_name TEXT
);

CREATE INDEX IF NOT EXISTS idx_bins_country ON bins(country_iso2);
CREATE INDEX IF NOT EXISTS idx_bins_issuer ON bins(issuer);
