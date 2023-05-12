BEGIN;

CREATE TABLE IF NOT EXISTS polygon_dev.agg_1_minute_dev (
    ticker_id INT NOT NULL,
    window_start_at TIMESTAMPTZ NOT NULL,
    open FLOAT NOT NULL,
    high FLOAT NOT NULL,
    low FLOAT NOT NULL,
    close FLOAT NOT NULL,
    volume INT NOT NULL,
    PRIMARY KEY (ticker_id, window_start_at),
    CONSTRAINT ticker_id_as_fk FOREIGN KEY (ticker_id) REFERENCES polygon_dev.ticker_dev(id) 
);

CREATE INDEX idx_agg_1_minute_ticker_id ON polygon_dev.agg_1_minute_dev USING BTREE (ticker_id);
CREATE INDEX idx_agg_1_minute_window_start_at ON polygon_dev.agg_1_minute_dev USING BTREE (window_start_at);


END;
