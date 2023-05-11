BEGIN;

CREATE TABLE IF NOT EXISTS polygon_dev.ticker_to_tag_dev (
    ticker_id INT NOT NULL,
    tag TEXT NOT NULL,
    CONSTRAINT ticker_id_be_fk FOREIGN KEY (ticker_id) REFERENCES ticker(id) 
);

CREATE INDEX idx_ticker_to_tag_tag ON ticker_to_tag_dev USING BTREE (tag);

END;