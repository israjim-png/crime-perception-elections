import pandas as pd
import geopandas as gpd
from shapely.geometry import Polygon

# 1. Load the DuckDB-consolidated comparative metrics
df_metrics = pd.read_parquet("data/processed/analytical_summary.parquet")

# 2. Ingest official geographic vector boundaries
spatial_path = "data/raw/05mun.shp"
gdf_boundaries = gpd.read_file(spatial_path)

# 3. Standardize column names and types for the join key
gdf_boundaries = gdf_boundaries.rename(columns={"CVE_MUN": "clv_muni"})
gdf_boundaries["clv_muni"] = gdf_boundaries["clv_muni"].astype(int)
if gdf_boundaries["clv_muni"].max() < 1000:
    gdf_boundaries["clv_muni"] = 5000 + gdf_boundaries["clv_muni"]

# 4. Standardize projection to WGS 84 (GPS Standard) for web mapping compatibility
gdf_boundaries = gdf_boundaries.to_crs(epsg=4326)

# 5. Execute vector attribute join
final_spatial_gdf = gdf_boundaries.merge(df_metrics, on="clv_muni", how="left")

# 6. Save the unified layer to a GeoPackage
final_spatial_gdf.to_file("data/processed/spatial_insights.gpkg", driver="GPKG")
print("Spatial vector join successful! Layer saved to data/processed/.")