# Heuro Land Knowledge Graph

## Project Overview
A geospatial data normalization and knowledge graph prototype for Khasra 798, Mataur village, Sardhana Tehsil, Meerut District, Uttar Pradesh.

## Study Area
- Village: Mataur
- Village code: 118661
- Tehsil: Sardhana (00732)
- District: Meerut (138)
- State: Uttar Pradesh
- Primary parcel: Khasra 798
- Khata: 00155
- Recorded area: 0.025 hectare (250 m²)
- Co-holder count: 16

## Data Sources
1. UP Bhulekh – land records and Khatauni.
2. UP BhuNaksha – cadastral map reference.
3. NASA POWER – daily climate observations.
4. OpenStreetMap – roads, railway and other infrastructure.

## Technology Stack
- Python
- Pandas
- PostgreSQL
- PostGIS
- SQLAlchemy
- GeoJSON
- NetworkX (if used for graph processing)

## Project Pipeline
1. Acquire raw datasets.
2. Normalize NASA POWER observations.
3. Normalize OpenStreetMap features into GeoJSON.
4. Structure land records.
5. Create PostgreSQL/PostGIS schema.
6. Import datasets into the database.
7. Create knowledge graph relationships.
8. Execute SQL queries for parcel, administrative, climate and infrastructure information.

## Dataset Summary
- NASA POWER: 31 daily observations for October 2026.
- OpenStreetMap: 150 normalized infrastructure features.
- Land records: primary parcel Khasra 798.
- Knowledge graph: administrative, parcel, climate and infrastructure relationships.

## Limitations
- The Khatauni copy is marked uncertified.
- Co-holder count is recorded; legal ownership is not independently verified.
- The supplied village reference coordinate is not the exact parcel centroid.
- OSM features are collected around the village reference coordinate; exact parcel-level distances are not calculated.
- The cadastral map report has not been converted into a GIS polygon.
- NASA POWER values represent gridded observations at the supplied coordinate, not direct measurements on the parcel.

## Reproducibility
Install dependencies using:

```bash
pip install -r requirements.txt
```

Configure PostgreSQL credentials in `.env`, create the database and execute `sql/schema.sql`.

Run the scripts in numerical order from `01` onward.

## AI Assistance
AI assistance was used for coding guidance, data normalization logic, SQL schema design and documentation. Source data was obtained from the listed public data providers.

## OpenStreetMap Attribution
© OpenStreetMap contributors. Data available under the Open Database License (ODbL).
