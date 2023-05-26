BEGIN;

CREATE TABLE IF NOT EXISTS event_dev.download_event_dev (
    id SERIAL PRIMARY KEY,
    ticker_id INT NOT NULL,
    source TEXT NOT NULL,
    multiplier INT NOT NULL DEFAULT 1,
    timespan TEXT NOT NULL,
    from_date DATE NOT NULL,
    to_date DATE NOT NULL,
    state TEXT NOT NULL DEFAULT 'pending',
    updated_at TIMESTAMP,
    CONSTRAINT download_event_dev_ticker_id_fkey
        FOREIGN KEY (ticker_id) REFERENCES info_dev.ticker_dev(id)
);

CREATE INDEX download_event_dev_source_state_idx
    ON event_dev.download_event_dev USING BTREE (source, state);

-- function for trigger on [updated_at] timestamp
CREATE OR REPLACE FUNCTION func_download_event_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- trigger on [updated_at] timestamp
CREATE TRIGGER trigger_download_event_updated_at
BEFORE UPDATE ON event_dev.download_event_dev
FOR EACH ROW
EXECUTE FUNCTION func_download_event_updated_at();

END;
