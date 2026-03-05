# ByteBites UML Class Diagrams

## Class Diagram Overview

```mermaid
classDiagram
    class Customer {
        - name: String
        - purchaseHistory: List~Transaction~
        + getName(): String
        + getPurchaseHistory(): List~Transaction~
        + addTransaction(transaction: Transaction): void
    }

    class FoodItem {
        - name: String
        - price: double
        - category: String
        - popularityRating: double
        + getName(): String
        + getPrice(): double
        + getCategory(): String
        + getPopularityRating(): double
    }

    class ItemCollection {
        - items: List~FoodItem~
        + addItem(item: FoodItem): void
        + removeItem(item: FoodItem): void
        + getAllItems(): List~FoodItem~
        + filterByCategory(category: String): List~FoodItem~
    }

    class Transaction {
        - customer: Customer
        - selectedItems: List~FoodItem~
        - totalCost: double
        + getCustomer(): Customer
        + getSelectedItems(): List~FoodItem~
        + addItem(item: FoodItem): void
        + removeItem(item: FoodItem): void
        + getTotalCost(): double
        + calculateTotal(): void
    }

    Customer "1" --> "*" Transaction : has
    Transaction "1" --> "*" FoodItem : contains
    ItemCollection "1" --> "*" FoodItem : manages
```

## Class Descriptions

### Customer
Represents a registered customer in the ByteBites system.
- **name**: Customer's name for identification
- **purchaseHistory**: Tracks all past transactions made by the customer

### FoodItem
Represents a food product available for purchase.
- **name**: Name of the food item (e.g., "Spicy Burger")
- **price**: Cost of the item
- **category**: Classification (e.g., "Drinks", "Desserts")
- **popularityRating**: Rating indicating how popular the item is

### ItemCollection
Manages the complete set of available food items and provides filtering capabilities.
- **items**: The full inventory of FoodItem objects
- **filterByCategory**: Allows browsing items by category (e.g., "Drinks" or "Desserts")
- **getAllItems**: Returns the complete list of available items

### Transaction
Represents a single purchase transaction for a customer.
- **customer**: The Customer making the purchase
- **selectedItems**: The FoodItem objects chosen for this transaction
- **totalCost**: The sum of all selected items' prices
- **calculateTotal**: Computes the total cost based on selected items
