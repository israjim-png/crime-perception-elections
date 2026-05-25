# Spatial Analysis: Crime Perception vs. Voting Behavior in Coahuila (2017-2023)

## Project Overview
An end-to-end spatial data pipeline evaluating how objective violence (homicides) and subjective safety feelings (ENSU insecurity perception) correlate with the incumbent administration's electoral trajectory across Coahuila's core urban centers.

## Tech Stack
**Engine:** Python, Pandas, DuckDB (In-Memory SQL Optimization)\
**Spatial:** GeoPandas, Shapely (CRS: `EPSG:4326`)\
**Storage:** Apache Parquet, Open GIS GeoPackage (`.gpkg`)\
**Viz:** Matplotlib, Seaborn

## Executive Key Findings
**Perceptual Dividend:** In Saltillo and Torreón, decreases in public insecurity perception strongly track with an increased vote share for the incumbent party.\
**The Border Anomaly:** In Piedras Negras, the incumbent party expanded its vote share despite a slight rise in public anxiety, while absolute homicide metrics remained low.\
**Subjective Priority:** The pipeline demonstrates that changes in *subjective public perception* align more closely with localized voting shifts than absolute administrative crime volumes.

## Pipeline Structure
### 1. Ingestion & Aggregation (`src/etl/clean_data.py`)
Extracts raw microdata, computes population-weighted survey metrics via DuckDB, aggregates monthly crime registries, and outputs an optimized delta matrix.
### 2. Geographic Vector Join (`src/etl/spatial_join.py`)
Ingests official municipal shapefiles, standardizes projection coordinates, maps structural 5-digit keys (clv_muni), and outputs a consolidated spatial database layer.
### 3. Visualization Layer (`src/analysis/eda_plots.py`)
Generates the three-panel diagnostic dashboard mapping state-wide electoral shifts, behavioral scatter correlations, and absolute homicide volume deltas.

## Data Sources
**Elections:** Instituto Electoral de Coahuila (IEC) municipal voting tables.\
**Crime:** Secretariado Ejecutivo del Sistema Nacional de Seguridad Pública (SESNSP).\
**Perception:** INEGI Encuesta Nacional de Seguridad Pública Urbana (ENSU) microdata.
