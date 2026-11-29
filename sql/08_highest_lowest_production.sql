-- Highest and lowest producing districts
SELECT "Dist Name", year_total_1000t
FROM (
    SELECT "Dist Name",
    -- total production calculation
    ("RICE PRODUCTION (1000 tons)" + "MAIZE PRODUCTION (1000 tons)" /* + all other crops */) AS year_total_1000t
    FROM crop_production
    WHERE "State Name" = 'Telangana' AND "Year" = 2017
) sub
ORDER BY year_total_1000t DESC
LIMIT 1; -- Highest: Warangal (~1660 K tons)

ORDER BY year_total_1000t ASC
LIMIT 1; -- Lowest: Adilabad (~874 K tons)
