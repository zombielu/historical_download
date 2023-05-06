BEGIN;

CREATE TABLE IF NOT EXISTS data_hub_v3.hub_meta_v3 (
	id SERIAL PRIMARY KEY,
	stage VARCHAR(32) NOT NULL DEFAULT 'dev',
	whitelabel INTEGER NOT NULL,
	customer INTEGER NOT NULL,
	type VARCHAR(32) NOT NULL,
	sub_type VARCHAR(32),
	name VARCHAR(128),
	tags JSONB,
	auth JSONB,
	config JSONB,
	deprecated_configs JSONB,
	set_id BIGINT, -- ref: data_hub_v3.sets_v3
	is_auth_encrypted BOOLEAN DEFAULT FALSE,
	is_eq_data BOOLEAN NOT NULL DEFAULT FALSE,
	is_ql_readable BOOLEAN NOT NULL DEFAULT FALSE,
	is_read_only BOOLEAN NOT NULL DEFAULT TRUE,
	is_ready BOOLEAN NOT NULL DEFAULT FALSE,
	is_locked BOOLEAN NOT NULL DEFAULT FALSE,
	allow_read_whitelabels INT[],
	allow_read_customers INT[],
	last_synced_at TIMESTAMP,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	updated_at TIMESTAMP,
	deprecated_at TIMESTAMP,
	is_deprecated BOOLEAN DEFAULT FALSE,
	info JSONB
);

-- indexes
CREATE INDEX IF NOT EXISTS hub_meta_v3_stage_idx
ON data_hub_v3.hub_meta_v3 (stage);

CREATE INDEX IF NOT EXISTS hub_meta_v3_whitelabel_idx
ON data_hub_v3.hub_meta_v3 (whitelabel);

CREATE INDEX IF NOT EXISTS hub_meta_v3_customer_idx
ON data_hub_v3.hub_meta_v3 (customer);

CREATE INDEX IF NOT EXISTS hub_meta_v3_type_idx
ON data_hub_v3.hub_meta_v3 (type);

CREATE INDEX IF NOT EXISTS hub_meta_v3_is_eq_data_idx
ON data_hub_v3.hub_meta_v3 (is_eq_data);

CREATE INDEX IF NOT EXISTS hub_meta_v3_is_ql_readable_idx
ON data_hub_v3.hub_meta_v3 (is_ql_readable);

CREATE INDEX IF NOT EXISTS hub_meta_v3_is_read_only_idx
ON data_hub_v3.hub_meta_v3 (is_read_only);

CREATE INDEX IF NOT EXISTS hub_meta_v3_is_ready_idx
ON data_hub_v3.hub_meta_v3 (is_ready);

CREATE INDEX IF NOT EXISTS hub_meta_v3_is_deprecated_idx
ON data_hub_v3.hub_meta_v3 (is_deprecated);

-- function for trigger on [updated_at] timestamp
CREATE OR REPLACE FUNCTION func_hub_update_updated_at()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = CURRENT_TIMESTAMP;
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- trigger on [updated_at] timestamp
CREATE TRIGGER trigger_hub_meta_v3_updated_at
BEFORE UPDATE ON data_hub_v3.hub_meta_v3
FOR EACH ROW
EXECUTE PROCEDURE func_hub_update_updated_at();

-- function for trigger on [deprecated_at] timestamp
CREATE OR REPLACE FUNCTION func_hub_update_deprecated_at()
RETURNS TRIGGER AS $$
BEGIN
  NEW.deprecated_at = CURRENT_TIMESTAMP;
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- trigger on [deprecated_at] timestamp
CREATE TRIGGER trigger_hub_meta_v3_deprecated_at
BEFORE UPDATE ON data_hub_v3.hub_meta_v3
FOR EACH ROW
WHEN (OLD.is_deprecated IS FALSE AND NEW.is_deprecated is true)
EXECUTE PROCEDURE func_hub_update_deprecated_at();

END;
