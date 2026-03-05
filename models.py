from __future__ import annotations

class FoodItem:
    def __init__(self, name: str, price: float, category: str, popularity_rating: int):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating

class ItemCollection:
    def __init__(self, items: list[FoodItem]):
        self.items = items

    def filter_by_category(self, category: str) -> list[FoodItem]:
        return [item for item in self.items if item.category == category]

class Customer:
    def __init__(self, name: str):
        self.name = name
        self.purchase_history: list[Transaction] = []

class Transaction:
    def __init__(self, customer: Customer, items: list[FoodItem]):
        self.customer = customer
        self.items = items
        self.total_cost = self.compute_total_cost()

    def compute_total_cost(self) -> float:
        return sum(item.price for item in self.items)

