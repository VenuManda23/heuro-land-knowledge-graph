
import os
import json
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

BASE = Path(__file__).resolve().parents[1]
load_dotenv(BASE / ".env")

url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

# Create or reuse administrative units
def get_admin(conn, name, admin_type, code, parent_id=None):
    existing = conn.execute(
        text("""
            SELECT admin_id FROM administrative_units
            WHERE name = :name AND admin_type = :admin_type
            AND admin_code = :code
        """),
        {"name": name, "admin_type": admin_type, "code": code}
    ).scalar()

    if existing:
        return existing

    return conn.execute(
        text("""
            INSERT INTO administrative_units
            (name, admin_type, admin_code, parent_id)
            VALUES (:name, :admin_type, :code, :parent_id)
            RETURNING admin_id
        """),
        {
            "name": name,
            "admin_type": admin_type,
            "code": code,
            "parent_id": parent_id
        }
    ).scalar()


with engine.begin() as conn:

    # 1. Administrative hierarchy
    state_id = get_admin(conn, "Uttar Pradesh", "state", "09")
    district_id = get_admin(conn, "Meerut", "district", "138", state_id)
    tehsil_id = get_admin(conn, "Sardhana", "tehsil", "00732", district_id)
    village_id = get_admin(conn, "Mataur", "village", "118661", tehsil_id)

    print("Administrative hierarchy imported.")

    # 2. Land records
    land_file = BASE / "data/processed/land_records.csv"
    land = pd.read_csv(land_file)

    for _, row in land.iterrows():
        if pd.isna(row["area_hectare"]):
            continue

        conn.execute(
            text("""
                INSERT INTO parcels (
                    parcel_id, khasra_no, khata_no, village_id,
                    area_hectare, area_sqm, co_holder_count, source_status
                )
                VALUES (
                    :parcel_id, :khasra_no, :khata_no, :village_id,
                    :area_hectare, :area_sqm, :co_holder_count, :source_status
                )
                ON CONFLICT (parcel_id) DO UPDATE SET
                    area_hectare = EXCLUDED.area_hectare,
                    area_sqm = EXCLUDED.area_sqm,
                    source_status = EXCLUDED.source_status
            """),
            {
                "parcel_id": row["parcel_id"],
                "khasra_no": str(int(row["khasra_no"])),
                "khata_no": str(row["khata_no"]),
                "village_id": village_id,
                "area_hectare": row["area_hectare"],
                "area_sqm": row["area_sqm"],
                "co_holder_count": int(row["co_holder_count"]),
                "source_status": row["source_status"]
            }
        )

    print("Land records imported.")

    # 3. OSM infrastructure
    osm_file = BASE / "data/processed/osm_infrastructure.geojson"

    with open(osm_file, encoding="utf-8") as f:
        osm_data = json.load(f)

    for feature in osm_data["features"]:
        p = feature["properties"]
        tags = p.get("other_tags", {})

        category = (
            p.get("railway")
            or p.get("highway")
            or p.get("waterway")
            or p.get("public_transport")
            or "other"
        )

        conn.execute(
            text("""
                INSERT INTO infrastructure (
                    osm_id, osm_type, name, category, tags, geom
                )
                VALUES (
                    :osm_id, :osm_type, :name, :category,
                    CAST(:tags AS JSONB),
                    ST_SetSRID(ST_GeomFromGeoJSON(:geometry), 4326)
                )
                ON CONFLICT (osm_id, osm_type) DO NOTHING
            """),
            {
                "osm_id": p["osm_id"],
                "osm_type": p["osm_type"],
                "name": p.get("name"),
                "category": category,
                "tags": json.dumps(tags),
                "geometry": json.dumps(feature["geometry"])
            }
        )

    print("OSM infrastructure imported.")

print("\nImport completed successfully!")
