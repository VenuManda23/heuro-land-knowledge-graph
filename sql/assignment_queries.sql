
-- 1. Primary parcel details
SELECT
    p.parcel_id,
    p.khasra_no,
    p.khata_no,
    p.area_hectare,
    p.area_sqm,
    p.co_holder_count,
    p.source_status
FROM parcels p
WHERE p.parcel_id = 'P001';


-- 2. Administrative hierarchy
WITH RECURSIVE hierarchy AS (
    SELECT admin_id, name, admin_type, admin_code, parent_id
    FROM administrative_units
    WHERE name = 'Mataur' AND admin_type = 'village'

    UNION ALL

    SELECT a.admin_id, a.name, a.admin_type, a.admin_code, a.parent_id
    FROM administrative_units a
    JOIN hierarchy h ON a.admin_id = h.parent_id
)
SELECT name, admin_type, admin_code
FROM hierarchy;


-- 3. Climate summary
SELECT
    COUNT(*) AS observation_days,
    ROUND(AVG(temperature_2m), 2) AS avg_temperature_c,
    ROUND(MIN(temperature_2m), 2) AS min_temperature_c,
    ROUND(MAX(temperature_2m), 2) AS max_temperature_c,
    ROUND(SUM(precipitation_mm), 2) AS total_precipitation_mm,
    ROUND(AVG(solar_radiation), 2) AS avg_solar_radiation
FROM climate_observations
WHERE parcel_id = 'P001';


-- 4. Infrastructure inventory
SELECT
    category,
    COUNT(*) AS feature_count
FROM infrastructure
GROUP BY category
ORDER BY feature_count DESC;


-- 5. Named infrastructure
SELECT
    name,
    category,
    osm_type,
    osm_id
FROM infrastructure
WHERE name IS NOT NULL
ORDER BY name;


-- 6. Knowledge graph relationships
SELECT
    subject_type,
    subject_id,
    predicate,
    object_type,
    object_id,
    confidence
FROM relationships
ORDER BY relationship_id;
