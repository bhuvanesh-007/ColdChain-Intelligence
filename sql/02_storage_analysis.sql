-- Q: How much storage infrastructure is available?
SELECT
    COUNT(*) AS total_facilities,
    SUM(Chambers) AS total_chambers,
    SUM(Capacity_MT) AS total_capacity_MT,
    AVG(Capacity_MT) AS avg_capacity_per_facility,
    MIN(Capacity_MT) AS min_capacity,
    MAX(Capacity_MT) AS max_capacity,
    SUM(Project_Cost_Lakhs) AS total_project_cost_lakhs,
    SUM(Subsidy_Sanctioned_Lakhs) AS total_subsidy_lakhs
FROM cold_storage
WHERE Status = 'Completed';
-- Result: 3 facilities, 9 chambers, 25,264.38 MT total, 8,421 avg
