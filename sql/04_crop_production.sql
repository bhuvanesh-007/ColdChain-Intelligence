-- Total production per district for Telangana in most recent year
SELECT
    "Dist Name" AS district,
    "Year",
    ("RICE PRODUCTION (1000 tons)"
     + "WHEAT PRODUCTION (1000 tons)"
     + "SORGHUM PRODUCTION (1000 tons)"
     + "PEARL MILLET PRODUCTION (1000 tons)"
     + "MAIZE PRODUCTION (1000 tons)"
     + "CHICKPEA PRODUCTION (1000 tons)"
     + "PIGEONPEA PRODUCTION (1000 tons)"
     + "MINOR PULSES PRODUCTION (1000 tons)"
     + "GROUNDNUT PRODUCTION (1000 tons)"
     + "SESAMUM PRODUCTION (1000 tons)"
     + "CASTOR PRODUCTION (1000 tons)"
     + "SUNFLOWER PRODUCTION (1000 tons)"
     + "SOYABEAN PRODUCTION (1000 tons)"
     + "SUGARCANE PRODUCTION (1000 tons)"
     + "COTTON PRODUCTION (1000 tons)"
    ) AS total_production_1000t
FROM crop_production
WHERE "State Name" = 'Telangana'
  AND "Year" = (SELECT MAX("Year") FROM crop_production WHERE "State Name" = 'Telangana')
ORDER BY total_production_1000t DESC;
/*
Warangal     | 2017 | ~1660
Karimnagar   | 2017 | ~1467
Nalgonda     | 2017 | ~1445
Nizamabad    | 2017 | ~1338
...
*/
