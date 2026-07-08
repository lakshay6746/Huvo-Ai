import json
from typing import Optional


def search_properties(
    location: Optional[str] = None,
    property_type: Optional[str] = None,
    max_price: Optional[int] = None,
    bedrooms: Optional[int] = None,
) -> list[dict]:
    """
    Search available property listings, optionally filtered by location,
    property type, maximum price, and number of bedrooms.

    Args:
        location: City or area to search in, e.g. "Jaipur". Case-insensitive
            substring match against each listing's location.
        property_type: Type of property, e.g. "apartment", "villa", "plot".
        max_price: Maximum price in rupees. Listings above this are excluded.
        bedrooms: Exact number of bedrooms required.

    Returns:
        A list of matching property listings, each a dict with keys such as
        location, type, price, and bedrooms.
    """
    with open("property.json", "r") as file:
        properties = json.load(file)

    results = []

    for p in properties:

        if location:
            if location.lower() not in p["location"].lower():
                continue

        if property_type:
            if property_type.lower() != p["type"].lower():
                continue
        if max_price:
            if p["price"] > max_price:
                continue

        if bedrooms:
            if p["bedrooms"] != bedrooms:
                continue

        results.append(p)

    return results