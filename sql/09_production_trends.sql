-- 5-year production trend for Nizamabad
SELECT "Year",
    "RICE PRODUCTION (1000 tons)" AS rice,
    "MAIZE PRODUCTION (1000 tons)" AS maize,
    "SUGARCANE PRODUCTION (1000 tons)" AS sugarcane
FROM crop_production
WHERE "State Name" = 'Telangana'
  AND "Dist Name" = 'Nizamabad'
  AND "Year" >= 2013
ORDER BY "Year";
/*
2013 | 1044.19 | 495.84 | 215.56
2014 |  620.53 | 284.00 | 133.45
2015 |  262.79 | 179.73 | 117.32
2016 | 1067.01 | 353.00 | 111.51
2017 |  968.95 | 383.45 | 136.87
*/
