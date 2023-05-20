BEGIN;

CREATE TABLE IF NOT EXISTS polygon_dev.ticker_to_tag_dev (
    ticker_id INT NOT NULL,
    tag TEXT NOT NULL,
    PRIMARY KEY (ticker_id, tag),
    CONSTRAINT ticker_to_tag_dev_ticker_id_fkey FOREIGN KEY (ticker_id) REFERENCES polygon_dev.ticker_dev(id) 
);

CREATE INDEX ticker_to_tag_dev_tag_idx ON polygon_dev.ticker_to_tag_dev USING BTREE (tag);

END;