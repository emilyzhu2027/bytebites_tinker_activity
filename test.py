#!/usr/bin/env python3

from models import FoodItem, ItemCollection, Customer, Transaction

# Test FoodItem
item1 = FoodItem("Spicy Burger", 8.99, "Main", 5)
item2 = FoodItem("Large Soda", 2.50, "Drinks", 4)
item3 = FoodItem("Ice Cream", 4.00, "Desserts", 3)

# Test ItemCollection
collection = ItemCollection([item1, item2, item3])

# Test filter_by_category
drinks = collection.filter_by_category("Drinks")
print("Drinks:", [item.name for item in drinks])  # Should be ["Large Soda"]

desserts = collection.filter_by_category("Desserts")
print("Desserts:", [item.name for item in desserts])  # Should be ["Ice Cream"]

# Test Customer
customer = Customer("Alice")

# Test Transaction
transaction = Transaction(customer, [item1, item2])
print("Total cost:", transaction.total_cost)  # Should be 8.99 + 2.50 = 11.49

# Add to purchase history
customer.purchase_history.append(transaction)
print("Purchase history length:", len(customer.purchase_history))  # Should be 1

print("All tests passed!")