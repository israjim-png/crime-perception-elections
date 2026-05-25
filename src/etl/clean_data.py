import pandas as pd
import duckdb

# 1. Ingest clean data frames from raw space
ensu_17 = pd.read_csv("data/raw/cb_ensu_02_2017.csv", low_memory=False)
ensu_23 = pd.read_csv("data/raw/ensu_cb_0623.csv", low_memory=False)
crime = pd.read_csv("data/raw/crime_records.csv")
electoral = pd.read_csv("data/raw/electoral_results.csv")

# 2. Dual-year processing engine via DuckDB

query = """
    WITH aggregated_crime AS (
        SELECT
            clv_muni,
            SUM(CASE WHEN Anio = 2017 THEN (Enero+Febrero+Marzo+Abril+Mayo+Junio+Julio+Agosto+Septiembre+Octubre+Noviembre+Diciembre) ELSE 0 END) AS homicides_2017,
            SUM(CASE WHEN Anio = 2023 THEN (Enero+Febrero+Marzo+Abril+Mayo+Junio+Julio+Agosto+Septiembre+Octubre+Noviembre+Diciembre) ELSE 0 END) AS homicides_2023
        FROM crime
        WHERE subtipo_delito = 'Homicidio doloso' AND Anio IN (2017, 2023)
        GROUP BY clv_muni 
    ),
    weighted_perception_2017 AS (
        SELECT
            (TRY_CAST(CVE_ENT AS INT) * 1000) + TRY_CAST(CVE_MUN AS INT) AS clv_muni,
            SUM(CASE WHEN TRY_CAST(BP1_1 AS INT) = 2 THEN TRY_CAST(FAC_SEL AS INT) ELSE 0 END) * 100 / SUM(TRY_CAST(FAC_SEL AS INT)) AS pct_insecure_2017
        FROM ensu_17
        WHERE TRY_CAST(CVE_ENT AS INT) = 5 AND TRY_CAST(CVE_MUN AS INT) IN (25, 30, 35) -- Piedras Negras, Saltillo, Torreón
        GROUP BY CVE_ENT, CVE_MUN
    ),
    weighted_perception_2023 AS (
        SELECT
            (TRY_CAST(CVE_ENT AS INT) * 1000) + TRY_CAST(CVE_MUN AS INT) AS clv_muni,
            SUM(CASE WHEN TRY_CAST(BP1_1 AS INT) = 2 THEN TRY_CAST(FAC_SEL AS INT) ELSE 0 END) * 100 / SUM(TRY_CAST(FAC_SEL AS INT)) AS pct_insecure_2023
        FROM ensu_23
        WHERE TRY_CAST(CVE_ENT AS INT) = 5 AND TRY_CAST(CVE_MUN AS INT) IN (25, 30, 35)
        GROUP BY CVE_ENT, CVE_MUN
    )
    SELECT
        e.clv_muni,
        e.nom_mun AS municipality,

        -- Calculated Changes (2023 - 2017)
        (c.homicides_2023 - c.homicides_2017) AS delta_homicides,
        (p23.pct_insecure_2023 - p17.pct_insecure_2017) AS delta_perception_pct,
        (e.incumbent_share_2023 - e.incumbent_share_2017) AS delta_incumbent_share_pct,
        (e.turnout_2023 - e.turnout_2017) AS delta_turnout_pct
    FROM electoral e
    JOIN aggregated_crime c ON e.clv_muni = c.clv_muni
    JOIN weighted_perception_2017 p17 ON e.clv_muni = p17.clv_muni
    JOIN weighted_perception_2023 p23 ON e.clv_muni = p23.clv_muni
"""

# 3. Compile matrix and export to Parquet
processed_df = duckdb.query(query).to_df()
processed_df.to_parquet("data/processed/analytical_summary.parquet", index=False)
print("ETL pipeline executed successfully! Output saved to Parquet file.")