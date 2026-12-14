"""Member 1: Loads distances and calculates base ticket fare."""

import csv
import os

ROUTES_PATH = os.path.join("data", "routes.csv")

CLASS_RATES = {
    "General": 0.50,
    "Sleeper": 1.20,
    "3AC": 2.50,
    "2AC": 3.50,
    "1AC": 5.00,
}


def load_routes(filepath=ROUTES_PATH):
    """Read routes.csv and return a dictionary of (source, dest): distance."""
    routes = {}
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            src = row["source"].strip().title()
            dest = row["destination"].strip().title()
            dist = float(row["distance_km"])
            routes[(src, dest)] = dist
            routes[(dest, src)] = dist
    return routes


def calculate_base_fare(distance_km, travel_class):
    """Calculate base fare before discounts."""
    if distance_km <= 0:
        raise ValueError("Distance must be positive.")
    if travel_class not in CLASS_RATES:
        raise ValueError("Unsupported travel class.")
    return round(float(distance_km) * CLASS_RATES[travel_class], 2)
