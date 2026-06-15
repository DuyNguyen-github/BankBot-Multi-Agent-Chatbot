"""Nearest branch search tool."""
from typing import Dict, Any
import logging
from langchain.tools import Tool
import pandas as pd
from pathlib import Path

logger = logging.getLogger(__name__)

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
BRANCH_CSV = DATA_DIR / "vietnam_bank_branches.csv"


def _haversine(lat1, lon1, lat2, lon2):
    from math import radians, cos, sin, sqrt, atan2

    lat1, lon1, lat2, lon2 = map(radians, [float(lat1), float(lon1), float(lat2), float(lon2)])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon/2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return 6371 * c


def make_branch_tool() -> Tool:
    def _fn(user_location: str = "Hanoi, Vietnam", top_n: int = 3) -> Dict[str, Any]:
        logger.info("Branch tool called for location=%s top_n=%s", user_location, top_n)
        df = pd.read_csv(BRANCH_CSV)
        # Default user coords: Hanoi
        user_coords = (21.0285, 105.8542)
        user_lat, user_lon = user_coords
        df["distance_km"] = df.apply(lambda row: _haversine(user_lat, user_lon, row["latitude"], row["longitude"]), axis=1)
        nearest = df.sort_values("distance_km").head(int(top_n))
        nearest["distance_km"] = nearest["distance_km"].round(2)
        results = nearest[["branch_name", "branch_address", "distance_km"]].to_dict(orient="records")
        return {"context": results, "source": "Branch Search"}

    return Tool.from_function(func=_fn, name="search_nearest_branch", description="Find nearest bank branch.")
def search_nearest_branch(q:str): return []
