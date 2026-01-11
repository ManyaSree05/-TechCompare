from .tools import compare_brands

class ComparisonAgent:
    """
    Agent to fetch and compare tech brands/models.
    """

    def __init__(self):
        pass

    def compare(self, brand1, brand2):
        """
        Compare two brands and return a dictionary with detailed analysis,
        including pros, cons, and tradeoff explanation.
        """
        return compare_brands(brand1, brand2)
