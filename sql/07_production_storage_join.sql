-- Production vs storage gap analysis
WITH prod AS (
    SELECT
        "Dist Name" AS district,
        SUM("RICE PRODUCTION (1000 tons)"
            + "MAIZE PRODUCTION (1000 tons)"
            + "COTTON PRODUCTION (1000 tons)"
            + "SUGARCANE PRODUCTION (1000 tons)"
            /* ... all crops */
        ) * 1000 AS production_MT  -- convert 1000 tons → MT
    FROM crop_production
    WHERE "State Name" = 'Telangana' AND "Year" = 2017
    GROUP BY "Dist Name"
),
stor AS (
    SELECT District, SUM(Capacity_MT) AS storage_MT
    FROM cold_storage GROUP BY District
)
SELECT
    p.district,
    p.production_MT,
    COALESCE(s.storage_MT, 0) AS storage_MT,
    p.production_MT - COALESCE(s.storage_MT, 0) AS gap_MT,
    ROUND(COALESCE(s.storage_MT, 0) / p.production_MT * 100, 2) AS storage_ratio_pct
FROM prod p
LEFT JOIN stor s ON LOWER(p.district) = LOWER(s.District)
ORDER BY gap_MT DESC;
/*
Warangal    | 1,660,000 | 0      | 1,660,000 | 0.00%
Karimnagar  | 1,467,000 | 0      | 1,467,000 | 0.00%
Nalgonda    | 1,445,000 | 0      | 1,445,000 | 0.00%
Nizamabad   | 1,338,000 | 7,362  | 1,330,638 | 0.55%
Khammam     |   958,000 | 10,000 |   948,000 | 1.04%
...
*/
