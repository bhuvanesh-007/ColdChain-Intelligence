-- District-wise storage summary
SELECT
    District,
    COUNT(*) AS num_facilities,
    SUM(Chambers) AS total_chambers,
    SUM(Capacity_MT) AS total_capacity_MT,
    SUM(Project_Cost_Lakhs) AS total_cost_lakhs,
    SUM(Subsidy_Sanctioned_Lakhs) AS total_subsidy_lakhs
FROM cold_storage
GROUP BY District
ORDER BY total_capacity_MT DESC;
/*
Khammam    | 1 | 4 | 10000.00    | 963.00  | 238.00
Ranga Reddy| 1 | 3 |  7902.38    | 730.00  | 173.80
Nizamabad  | 1 | 2 |  7362.00    | 960.98  | 157.83
*/
