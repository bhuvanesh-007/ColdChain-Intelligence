-- Cold Storage table structure
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'cold_storage';

-- Count records
SELECT COUNT(*) AS total_records FROM cold_storage;
SELECT COUNT(*) AS total_records FROM crop_production;
SELECT COUNT(*) AS total_records FROM market_prices;
