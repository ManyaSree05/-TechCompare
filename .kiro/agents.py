# .kiro/agents.py

from .tools import get_brand_info

class ComparisonAgent:
    """
    Agent to fetch and compare tech brands/models.
    """

    def __init__(self):
        pass

    def compare(self, brand1, brand2):
        """
        Compare two brands and return a dictionary with details.
        """
        info1 = get_brand_info(brand1)
        info2 = get_brand_info(brand2)

        comparison = {
            brand1: info1,
            brand2: info2
        }

        return comparison
