import geopandas as gpd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load integrated geospatial data
gdf = gpd.read_file("data/processed/spatial_insights.gpkg")

# Filter rows to capture primary tracking hubs containing urban perception metrics
gdf_hubs = gdf[gdf["delta_perception_pct"].notna()].copy()

# 2. Establish visualization canvas
fig, axes = plt.subplots(1, 3, figsize=(24, 7), gridspec_kw={'width_ratios': [1.2, 1, 1.2]})
sns.set_theme(style="whitegrid")

# --- PANEL 1: State Choropleth (Δ Incumbent Vote Share) ---
# Map all 38 municipalities using a divergent color scheme centered on 0
gdf.plot(
    column="delta_incumbent_share_pct",
    cmap="RdBu_r",  # Red = Incumbent lost ground, Blue = Incumbent gained ground
    legend=True,
    legend_kwds={'label': "Change in Vote Share (%)", 'orientation': "horizontal", 'pad': 0.05},
    missing_kwds={"color": "#e0e0e0", "label": "Missing Data"},
    edgecolor="white",
    linewidth=0.4,
    ax=axes[0]
)
axes[0].set_title("A. Spatial Shift in Incumbent Vote Share\n(2023 vs. 2017)", fontsize=12, fontweight="bold")
axes[0].axis("off")

# --- PANEL 2: Behavioral Scatter Analysis (Perception vs. Vote Share) ---
sns.scatterplot(
    data=gdf_hubs,
    x="delta_perception_pct",
    y="delta_incumbent_share_pct",
    hue="municipality",
    s=350,
    palette="Dark2",
    edgecolor="black",
    zorder=3,
    ax=axes[1]
)
# Add origin baseline reference lines
axes[1].axhline(0, color="darkgray", linestyle="--", linewidth=1.2, zorder=1)
axes[1].axvline(0, color="darkgray", linestyle="--", linewidth=1.2, zorder=1)

axes[1].set_title("B. Public Perception vs. Electoral Outcome\n(Targeted Urban Hubs)", fontsize=12, fontweight="bold")
axes[1].set_xlabel("Δ Feeling of Insecurity (%)\n[Right = Group Feels Less Safe]", fontsize=10)
axes[1].set_ylabel("Δ Incumbent Vote Share (%)", fontsize=10)
axes[1].legend(title="Urban Hub", loc="upper right")

# --- PANEL 3: Hybrid Bubble Map (Material Crime Deltas + Hub Locations) ---
# Draw the full state polygon boundaries as a light neutral baseline frame
gdf.plot(color="#f5f5f5", edgecolor="#bcbcbc", linewidth=0.5, ax=axes[2])

# Overlay a localized choropleth layer displaying the absolute changes in homicide volumes
gdf.plot(
    column="delta_homicides",
    cmap="YlOrRd",
    legend=True,
    legend_kwds={'label': "Absolute Δ Homicides", 'orientation': "horizontal", 'pad': 0.05},
    edgecolor="#bcbcbc",
    linewidth=0.5,
    ax=axes[2]
)

# Label the names of your key urban survey centers directly onto the spatial frame
for _, row in gdf_hubs.iterrows():
    # Capture geometry centroid to place annotations safely
    centroid = row['geometry'].centroid
    axes[2].annotate(
        text=row['municipality'],
        xy=(centroid.x, centroid.y),
        xytext=(3, 3),
        textcoords="offset points",
        fontsize=10,
        fontweight="bold",
        bbox={
            "boxstyle": "round,pad=0.2",
            "facecolor": "white",
            "alpha": 0.7,
            "edgecolor": "gray",
            "linewidth": 0.5
        }
    )

axes[2].set_title("C. Homicide Volume Deltas\n& Primary Survey Target Hubs", fontsize=12, fontweight="bold")
axes[2].axis("off")

# 3. Save clean consolidated workspace layout
plt.tight_layout()
plt.savefig("output/analytical_trends.png", dpi=300, bbox_inches="tight")
print("Production dashboard maps successfully compiled and exported to output/analytical_trends.png!")