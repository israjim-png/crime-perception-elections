import pandas as pd
import duckdb

# 1. Load raw CSV data
crime = pd.read_csv("data/raw/crime_records.csv")
perception = pd.read_csv("data/raw/perception_survey.csv")
electoral = pd.read_csv("data/raw/electoral_results.csv")

# 2. Run analytical SQL transformations

query = """
    SELECT
        c.clv_muni,
        c.municipality,
        (c.homicides * 100000.0) / c.population AS homicides_per_100k,
        p.safety_perception_score,
        (e.votes_cast * 100.0) / e.total_voters AS turnout_pct,
        (e.incumbent_votes * 100.0) / e.votes_cast AS incumbent_vote_share_pct
    FROM crime c
    JOIN perception p ON c.clv_muni = p.clv_muni
    JOIN electoral e ON c.clv_muni = e.clv_muni
"""

# 3. Execute query and export to optimised Parquet file
processed_df = duckdb.query(query).to_df()
processed_df.to_parquet("data/processed/analytical_summary.parquet", index=False)
print("ETL pipeline executed successfully! Output saved to Parquet file.")