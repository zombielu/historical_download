BEGIN;

CREATE TABLE IF NOT EXISTS polygon_dev.ticker_to_tag_dev (
    ticker_id INT NOT NULL,
    tag TEXT NOT NULL,
    PRIMARY KEY (ticker_id, tag),
    CONSTRAINT ticker_id_be_fk FOREIGN KEY (ticker_id) REFERENCES polygon_dev.ticker_dev(id) 
);

CREATE INDEX idx_ticker_to_tag_tag ON polygon_dev.ticker_to_tag_dev USING BTREE (tag);

END;