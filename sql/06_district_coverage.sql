-- Unique districts in crop dataset (Telangana)
SELECT DISTINCT "Dist Name"
FROM crop_production
WHERE "State Name" = 'Telangana'
ORDER BY "Dist Name";
-- Returns: Adilabad, Hyderabad, Karimnagar, Khammam, Mahabubnagar, Medak, Nalgonda, Nizamabad, Warangal

-- Unique districts in cold storage dataset
SELECT DISTINCT District
FROM cold_storage
ORDER BY District;
-- Returns: Khammam, Nizamabad, Ranga Reddy

-- Districts with cold storage but not in crop data
SELECT DISTINCT District FROM cold_storage
WHERE LOWER(District) NOT IN (
    SELECT LOWER("Dist Name") FROM crop_production WHERE "State Name" = 'Telangana'
);
-- Returns: Ranga Reddy (name mismatch)
