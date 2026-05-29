"""
Healthy Restaurants Nearby API (Nearby Only)
===========================================
FastAPI backend to find nearby healthy restaurants based on location.

Endpoint:
    GET  /api/restaurants/nearby  → Get restaurants sorted by distance
"""

import csv
import math
import os
from typing import Optional, List
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# ============================================================
# Data Models
# ============================================================

class Restaurant(BaseModel):
    id: int
    name: str
    name_ar: str
    city: str
    area: str
    address: str
    latitude: float
    longitude: float
    category: str
    cuisine_type: str
    healthy_score: int
    price_range: str
    phone: Optional[str] = None
    website: Optional[str] = None
    distance_km: Optional[float] = None


class NearbyResponse(BaseModel):
    restaurants: List[Restaurant]
    total: int
    user_lat: float
    user_lng: float
    radius_km: float


# ============================================================
# Distance Calculation (Haversine Formula)
# ============================================================

def haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great-circle distance between two points
    on Earth using the Haversine formula.
    Returns distance in kilometers.
    """
    R = 6371.0  # Earth's radius in km

    lat1_rad = math.radians(lat1)
    lat2_rad = math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (math.sin(dlat / 2) ** 2 +
         math.cos(lat1_rad) * math.cos(lat2_rad) *
         math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return round(R * c, 2)


# ============================================================
# Load Restaurant Data from CSV
# ============================================================

def load_restaurants() -> List[dict]:
    """Load restaurant data from the CSV file."""
    csv_path = os.path.join(os.path.dirname(__file__), "healthy_restaurants_egypt.csv")
    
    restaurants = []
    if not os.path.exists(csv_path):
        print(f"[Warning] CSV file not found at {csv_path}. Starting with empty data.")
        return restaurants

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            restaurants.append({
                "id": int(row["id"]),
                "name": row["name"],
                "name_ar": row["name_ar"],
                "city": row["city"],
                "area": row["area"],
                "address": row["address"],
                "latitude": float(row["latitude"]),
                "longitude": float(row["longitude"]),
                "category": row["category"],
                "cuisine_type": row["cuisine_type"],
                "healthy_score": int(row["healthy_score"]),
                "price_range": row["price_range"],
                "phone": row.get("phone") or None,
                "website": row.get("website") or None,
            })
    return restaurants


# ============================================================
# Initialize FastAPI App
# ============================================================

app = FastAPI(
    title="🍽️ Healthy Restaurants Nearby API",
    description="API to find nearby healthy restaurants across Egypt.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ALL_RESTAURANTS: List[dict] = []

@app.on_event("startup")
def startup():
    global ALL_RESTAURANTS
    ALL_RESTAURANTS = load_restaurants()
    print(f"[OK] Loaded {len(ALL_RESTAURANTS)} restaurants from CSV")


# ============================================================
# API Endpoint
# ============================================================

@app.get("/api/restaurants/nearby", response_model=NearbyResponse)
def get_nearby_restaurants(
    lat: float = Query(..., description="User's latitude", example=30.0444),
    lng: float = Query(..., description="User's longitude", example=31.2357),
    radius: float = Query(10.0, description="Search radius in km (default 10)", ge=0.1, le=100),
    category: Optional[str] = Query(None, description="Filter by category"),
    city: Optional[str] = Query(None, description="Filter by city"),
    min_score: int = Query(1, description="Minimum healthy score (1-10)", ge=1, le=10),
    sort_by: str = Query("distance", description="Sort by: 'distance', 'healthy_score', 'name'"),
    limit: int = Query(20, description="Max results to return", ge=1, le=100),
):
    """
    🔍 Get nearby healthy restaurants sorted by distance.
    """
    results = []

    for r in ALL_RESTAURANTS:
        dist = haversine(lat, lng, r["latitude"], r["longitude"])

        if dist > radius:
            continue

        if category and category.lower() not in r["category"].lower() and category.lower() not in r["cuisine_type"].lower():
            continue

        if city and city.lower() != r["city"].lower():
            continue

        if r["healthy_score"] < min_score:
            continue

        restaurant = Restaurant(**r, distance_km=dist)
        results.append(restaurant)

    # Sorting
    if sort_by == "distance":
        results.sort(key=lambda x: x.distance_km)
    elif sort_by == "healthy_score":
        results.sort(key=lambda x: -x.healthy_score)
    elif sort_by == "name":
        results.sort(key=lambda x: x.name)

    results = results[:limit]

    return NearbyResponse(
        restaurants=results,
        total=len(results),
        user_lat=lat,
        user_lng=lng,
        radius_km=radius,
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("restaurant_api:app", host="127.0.0.1", port=8002, reload=True)