
# Heuro Land Knowledge Graph Ontology

```mermaid
graph TD
    State --> District
    District --> Tehsil
    Tehsil --> Village
    Village --> Parcel

    Parcel --> Khasra
    Parcel --> Khata
    Parcel --> ClimateObservation
    Parcel -. study-area association .-> Infrastructure

    Parcel --> Provenance
    ClimateObservation --> Provenance
    Infrastructure --> Provenance
```

## Core entities

- State
- District
- Tehsil
- Village
- Parcel
- Khasra
- Khata
- ClimateObservation
- Infrastructure
- Provenance

## Core relationships

- located_in
- has_khasra
- has_khata
- has_climate_observation
- has_study_area_infrastructure
- derived_from

## Important distinction

Infrastructure features are associated with the study area,
not confirmed as being adjacent to Khasra 798.
The exact cadastral polygon has not yet been extracted.
