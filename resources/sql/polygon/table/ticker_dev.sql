BEGIN;

CREATE TABLE IF NOT EXISTS polygon_dev.ticker_dev (
    id SERIAL PRIMARY KEY,
    symbol TEXT NOT NULL,
    description JSONB,
    market TEXT,
    type TEXT
);

CREATE INDEX idx_ticker_symbol ON polygon_dev.ticker_dev USING HASH (symbol);

END;
