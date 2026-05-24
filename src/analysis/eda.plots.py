import geopandas as gpd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load integrated geospatial data
gdf = gpd.read_file("data/processed/spatial_insights.gpkg")

# 2. Set up plotting canvas
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Plot 1: Safety Perception Map
gdf.plot(column="safety_perception_score", cmap="Reds", legend=True, ax=axes[0])
axes[0].set_title("Safety Perception Score by Municipality")
axes[0].axis("off")

# Plot 2: Correlation Scatterplot (Perception vs Incumbent Vote Share)
sns.scatterplot(
    data=gdf,
    x="safety_perception_score",
    y="incumbent_vote_share_pct",
    hue="municipality",
    s=200,
    ax=axes[1]
)
axes[1].set_title("Perception vs. Incumbent Vote Share")
axes[1].set_xlabel("Safety Perception Score (Higher = Feels Safer)")
axes[1].set_ylabel("Incumbent Vote Share (%)")

# 3. Save output image
plt.tight_layout()
plt.savefig("output/analytical_trends.png", dpi=300)
print("Plots generated successfully! Visualization saved to output/.")