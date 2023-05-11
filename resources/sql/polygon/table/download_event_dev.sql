BEGIN;

-- ENUM type for status
CREATE TYPE download_status AS ENUM('pending', 'queuing', 'processing', 'successful', 'failed', 'skipped');

CREATE TABLE IF NOT EXISTS polygon_dev.download_event_dev (
    id SERIAL PRIMARY KEY,
    ticker_id INT,
    multiplier INT NOT NULL DEFAULT 1,
    timespan TEXT NOT NULL,
    from DATE NOT NULL,
    to DATE NOT NULL,
    status download_status NOT NULL DEFAULT 'pending',
    updated_at TIMESTAMP,
    CONSTRAINT ticker_id_fk FOREIGN KEY (ticker_id) REFERENCES ticker(id) 
);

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
BEFORE UPDATE ON polygon_dev.download_event_dev
FOR EACH ROW
EXECUTE FUNCTION func_download_event_updated_at();


END;
