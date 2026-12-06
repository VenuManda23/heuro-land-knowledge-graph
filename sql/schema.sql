
CREATE EXTENSION IF NOT EXISTS postgis;

-- Administrative hierarchy
CREATE TABLE IF NOT EXISTS administrative_units (
    admin_id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    admin_type TEXT NOT NULL,
    admin_code TEXT,
    parent_id INTEGER REFERENCES administrative_units(admin_id)
);

-- Land parcels
CREATE TABLE IF NOT EXISTS parcels (
    parcel_id TEXT PRIMARY KEY,
    khasra_no TEXT NOT NULL,
    khata_no TEXT,
    village_id INTEGER REFERENCES administrative_units(admin_id),
    area_hectare NUMERIC(12,6),
    area_sqm NUMERIC(12,2),
    co_holder_count INTEGER,
    source_status TEXT,
    geom geometry(Polygon, 4326)
);

-- Nearby infrastructure from OSM
CREATE TABLE IF NOT EXISTS infrastructure (
    infrastructure_id SERIAL PRIMARY KEY,
    osm_id BIGINT NOT NULL,
    osm_type TEXT,
    name TEXT,
    category TEXT,
    tags JSONB,
    geom geometry(Geometry, 4326),
    UNIQUE(osm_id, osm_type)
);

-- Climate observations from NASA POWER
CREATE TABLE IF NOT EXISTS climate_observations (
    observation_id SERIAL PRIMARY KEY,
    parcel_id TEXT REFERENCES parcels(parcel_id),
    observation_date DATE NOT NULL,
    temperature_2m NUMERIC,
    precipitation_mm NUMERIC,
    solar_radiation NUMERIC,
    latitude NUMERIC,
    longitude NUMERIC,
    source TEXT
);

-- Provenance / source tracking
CREATE TABLE IF NOT EXISTS data_sources (
    source_id SERIAL PRIMARY KEY,
    source_name TEXT NOT NULL,
    source_url TEXT,
    dataset_file TEXT,
    retrieval_date DATE,
    reliability_status TEXT,
    notes TEXT
);

-- Knowledge graph relationships
CREATE TABLE IF NOT EXISTS relationships (
    relationship_id SERIAL PRIMARY KEY,
    subject_type TEXT NOT NULL,
    subject_id TEXT NOT NULL,
    predicate TEXT NOT NULL,
    object_type TEXT NOT NULL,
    object_id TEXT NOT NULL,
    confidence TEXT,
    source_id INTEGER REFERENCES data_sources(source_id)
);

CREATE INDEX IF NOT EXISTS idx_infrastructure_geom
ON infrastructure USING GIST (geom);

CREATE INDEX IF NOT EXISTS idx_parcels_geom
ON parcels USING GIST (geom);
