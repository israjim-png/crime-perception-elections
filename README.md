# Spatial Analysis: Crime Perception vs. Voting Behavior

## Objective
An end-to-end Python & SQL data pipeline exploring how municipal crime rates and subjective safety perceptions correlate with incumbent voting patterns.

## Stack
* **Data Processing:** Python, Pandas, DuckDB (SQL Engine), PyArrow
* **Geospatial & Viz:** GeoPandas, Matplotlib, Seaborn
* **Data Layer:** Parquet, GeoPackage (GPKG)

## Execution Pipeline
1. `src/etl/clean_data.py`: Aggregates CSV inputs using SQL and exports to Parquet.
2. `src/etl/spatial_join.py`: Merges attributes onto vector bounding shapes to generate geographic outputs.
3. `src/analysis/eda_plots.py`: Generates spatial maps and behavioral scatter plots saved in `/output`.