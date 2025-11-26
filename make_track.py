# %%
# Import

import pandas as pd
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from pathlib import Path
import argparse

#%%
parser = argparse.ArgumentParser(description="Process a folder and file type.")
parser.add_argument(
    "-folder",
    type=Path,
    default=Path("sample_track.csv"),  # default path as Path object
    help="Path to the input file"
)

parser.add_argument(
    "-ftype",
    type=str,
    default="png",
    help="Output file type/format"
)

args = parser.parse_args()



# %%
# Link to csv file

# Change path if needed
csv_file_path = Path(args.folder)

csv_file_path

print(f"Processing file: {csv_file_path.stem}")

# %%
# Define longitudes and latitudes keys
lat_key = "lat"
lon_key = "lon"

# %%
# -------------------------------
# Load CSV
# -------------------------------
df = pd.read_csv(csv_file_path)   

df.head()

# %%
# Define longitudes and latitudes
lons = df[lon_key].values
lats = df[lat_key].values

# %%
# -------------------------------
# Create North Pole Map
# -------------------------------
fig = plt.figure(figsize=(8, 8))
print("Creating map...")
center_lon = df["lon"].mean()

# Projections:
# Clips the map to a circle, showing only part of the Arctic with data.
# ax = plt.axes(projection=ccrs.Orthographic(0, 90))

# Projection centered on mean longitude of the track
ax = plt.axes(projection=ccrs.Orthographic(center_lon, 90))

# This will always show 100% of the Arctic, no clipping, full control of extent.
# ax = plt.axes(projection=ccrs.NorthPolarStereo())

# Add map features
ax.add_feature(cfeature.LAND, zorder=1, facecolor="lightgray")
ax.add_feature(cfeature.COASTLINE, linewidth=0.5)
ax.gridlines(draw_labels=False)

# -------------------------------
# Plot ship track
# -------------------------------
ax.plot(
    lons,
    lats,
    transform=ccrs.PlateCarree(),   # Data are in lon/lat
    linewidth=2,
    color="red",
    label="Ship Track"
)

ax.legend(loc="lower left")

# -------------------------------
# Optional: Adjust plot limits
# only usable for Orthographic projection
# -------------------------------
#ax.set_extent([-180, 180, 1, 90], crs=ccrs.PlateCarree())
# Example:
# ax.set_extent([lon_min, lon_max, lat_min, lat_max], crs=ccrs.PlateCarree())

plt.title("Arctic Ship Track")

print(f"Saving plot... (this may take a few seconds)")
plt.savefig(f"output/track_{csv_file_path.stem}.{args.ftype}", dpi=72, bbox_inches="tight")
#plt.show()
plt.close()

# %%


