# .kiro/tools.py

from data.brands import BRAND_DATA

def get_brand_info(brand_name):
    """
    Fetch brand information from BRAND_DATA.
    """
    return BRAND_DATA.get(brand_name, {
        "popular_models": [],
        "price_range": "N/A",
        "strengths": "N/A"
    })
