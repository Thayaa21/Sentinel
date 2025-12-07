import os
from pystac_client import Client
from dotenv import load_dotenv

# 1. Load Credentials (just to check they exist, though search is often public)
load_dotenv()

# 2. Define Area of Interest (Cushing, OK)
# Bounding Box: [min_lon, min_lat, max_lon, max_lat]
bbox = [-96.79, 35.97, -96.74, 36.00]

# 3. Connect to the API
# The STAC API allows us to search metadata without downloading images
api_url = "https://earth-search.aws.element84.com/v1"
client = Client.open(api_url)

print("🛰️  Scanning Sentinel-2 catalog for Cushing, OK...")

# 4. Search Query
search = client.search(
    collections=["sentinel-2-l2a"],  # Level 2A = Ready for analysis
    bbox=bbox,
    datetime="2023-01-01/2023-12-31", # Full year to capture seasons
    query={"eo:cloud_cover": {"lt": 10}}, # Filter: Less than 10% clouds
    limit=100
)

# 5. Process Results
items = search.item_collection()
print(f"✅ Found {len(items)} scenes matching criteria.")

# 6. Save the list (and print the first few)
if len(items) > 0:
    print("\nTop 5 Scenes found:")
    for item in items[:5]:
        date = item.properties['datetime']
        clouds = item.properties['eo:cloud_cover']
        print(f"📅 Date: {date} | ☁️ Clouds: {clouds}% | ID: {item.id}")
else:
    print("❌ No images found. Check coordinates or widen search parameters.")