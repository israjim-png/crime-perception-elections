import pandas as pd
import geopandas as gpd
from shapely.geometry import Polygon

# 1. Read processed analytical metrics
df = pd.read_parquet("data/processed/analytical_summary.parquet")

# 2. Build mock geometry shapes representing municipalities
squares = [
    Polygon([(0, 0), (0, 1), (1, 1), (1, 0)]), # Saltillo bounding block
    Polygon([(1, 0), (1, 1), (2, 1), (2, 0)]), # Torreon bounding block
    Polygon([(2, 0), (2, 1), (3, 1), (3, 0)])  # Monclova bounding block
]

# 3. Create active GeoDataFrame
spatial_dict = {"clv_muni": [5001, 5002, 5003], "geometry": squares}
gdf_boundaries = gpd.GeoDataFrame(spatial_dict, crs="EPSG:4326")

# 4. Execute vector attribute join
final_spatial_gdf = gdf_boundaries.merge(df, on="clv_muni")

# 5. Export to GeoPackage (standard production format)
final_spatial_gdf.to_file("data/processed/spatial_insights.gpkg", driver="GPKG")
print("Spatial vector join successful! Layer saved to data/processed/.")
