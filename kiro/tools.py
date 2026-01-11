from data.brands import BRAND_DATA
import re


def get_brand_info(brand_name):
    """
    Fetch brand information from BRAND_DATA.
    """
    return BRAND_DATA.get(brand_name, {
        "popular_models": [],
        "price_range": "N/A",
        "strengths": "N/A"
    })


def _parse_price_upper(price_range):
    """Extract an upper numeric bound from a price range string, or None."""
    if not price_range or price_range == "N/A":
        return None
    nums = re.findall(r"\d+", price_range.replace(',', ''))
    if not nums:
        return None
    # assume last number is the upper bound
    try:
        return int(nums[-1])
    except ValueError:
        return None


def generate_analysis(brand_name):
    """Generate pros, cons and tradeoff hints for a brand."""
    info = get_brand_info(brand_name)
    strengths = info.get("strengths", "")
    pros = [s.strip().capitalize() for s in strengths.split(",") if s.strip()]

    cons = []
    price_upper = _parse_price_upper(info.get("price_range", ""))
    if price_upper is not None:
        if price_upper >= 1500:
            cons.append("Expensive compared to alternatives")
        elif price_upper <= 250:
            pros.append("Good value for budget buyers")
    # heuristics based on strengths
    low_end_keywords = ["budget", "budget-friendly", "budget friendly", "basic"]
    premium_keywords = ["premium", "ecosystem", "performance"]
    s_lower = strengths.lower()
    if any(k in s_lower for k in low_end_keywords):
        cons.append("May lack advanced features or top-tier performance")
    if any(k in s_lower for k in premium_keywords):
        pros.append("Strong ecosystem and performance")
    if "affordability" in s_lower or "affordable" in s_lower:
        pros.append("Affordable options available")

    # remove duplicates and normalize
    pros = list(dict.fromkeys([p for p in pros if p]))
    cons = list(dict.fromkeys([c for c in cons if c]))

    # short tradeoff hint
    tradeoff = []
    if price_upper is not None:
        if price_upper >= 1500:
            tradeoff.append("Higher cost buys premium design and performance")
        elif price_upper <= 250:
            tradeoff.append("Lower cost but may trade off features or build quality")
    else:
        tradeoff.append("Balance features, ecosystem, and price according to needs")

    return {
        "pros": pros,
        "cons": cons,
        "tradeoff_hints": tradeoff
    }


def compare_brands(brand1, brand2):
    """Compare two brands and return detailed analysis and a tradeoff explanation."""
    info1 = get_brand_info(brand1)
    info2 = get_brand_info(brand2)

    analysis1 = generate_analysis(brand1)
    analysis2 = generate_analysis(brand2)

    # Determine relative price guidance
    p1 = _parse_price_upper(info1.get("price_range", ""))
    p2 = _parse_price_upper(info2.get("price_range", ""))
    if p1 is None or p2 is None:
        price_cmp = "Price information incomplete for one or both brands."
    else:
        if p1 > p2:
            price_cmp = f"{brand1} tends to be pricier than {brand2}."
        elif p1 < p2:
            price_cmp = f"{brand2} tends to be pricier than {brand1}."
        else:
            price_cmp = f"Both brands have similar top-end prices."

    # strengths comparison
    s1 = info1.get("strengths", "")
    s2 = info2.get("strengths", "")

    tradeoff_explanation = (
        f"{price_cmp} {brand1}: {s1}. {brand2}: {s2}. "
        "Choose the pricier option for premium performance and ecosystem; choose the cheaper option for value and affordability."
    )

    return {
        brand1: {**info1, **analysis1},
        brand2: {**info2, **analysis2},
        "tradeoff_explanation": tradeoff_explanation
    }
