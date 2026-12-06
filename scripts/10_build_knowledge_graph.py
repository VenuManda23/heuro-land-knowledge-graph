
import os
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

relationships = [
    ("Parcel", "P001", "has_khasra", "Khasra", "798"),
    ("Parcel", "P001", "has_khata", "Khata", "00155"),
    ("Parcel", "P001", "located_in", "Village", "118661"),
    ("Village", "118661", "located_in", "Tehsil", "00732"),
    ("Tehsil", "00732", "located_in", "District", "138"),
    ("District", "138", "located_in", "State", "09"),
]

with engine.begin() as conn:

    # Link parcel to climate observations
    relationships.append((
        "Parcel", "P001", "has_climate_observation",
        "ClimateDataset", "NASA_POWER_202610"
    ))

    # Link parcel to OSM infrastructure in study-area dataset.
    # This is a study-area association, not verified parcel proximity.
    relationships.append((
        "Parcel", "P001", "has_study_area_infrastructure",
        "InfrastructureDataset", "OSM_20261206"
    ))

    for subject_type, subject_id, predicate, object_type, object_id in relationships:
        conn.execute(
            text("""
                INSERT INTO relationships (
                    subject_type, subject_id, predicate,
                    object_type, object_id, confidence
                )
                SELECT
                    :st, :sid, :pred, :ot, :oid, :confidence
                WHERE NOT EXISTS (
                    SELECT 1 FROM relationships
                    WHERE subject_type = :st
                      AND subject_id = :sid
                      AND predicate = :pred
                      AND object_type = :ot
                      AND object_id = :oid
                )
            """),
            {
                "st": subject_type,
                "sid": subject_id,
                "pred": predicate,
                "ot": object_type,
                "oid": object_id,
                "confidence": "verified" if predicate != "has_study_area_infrastructure"
                    else "study_area_association"
            }
        )

print("Knowledge graph relationships created:", len(relationships))
