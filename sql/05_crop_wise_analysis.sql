-- Crop-wise production totals for Telangana, 2017
SELECT 'Rice' AS crop, SUM("RICE PRODUCTION (1000 tons)") AS total_1000t
FROM crop_production WHERE "State Name" = 'Telangana' AND "Year" = 2017
UNION ALL
SELECT 'Maize', SUM("MAIZE PRODUCTION (1000 tons)")
FROM crop_production WHERE "State Name" = 'Telangana' AND "Year" = 2017
UNION ALL
SELECT 'Cotton', SUM("COTTON PRODUCTION (1000 tons)")
FROM crop_production WHERE "State Name" = 'Telangana' AND "Year" = 2017
UNION ALL
SELECT 'Sugarcane', SUM("SUGARCANE PRODUCTION (1000 tons)")
FROM crop_production WHERE "State Name" = 'Telangana' AND "Year" = 2017
-- ... (repeat for all crops)
ORDER BY total_1000t DESC;
-- Result: Rice 6,266.5, Maize 2,452.2, Sugarcane 1,538.5, Cotton 1,074.5, ...
