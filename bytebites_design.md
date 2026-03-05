# ByteBites Design

## UML Class Diagram

```mermaid
classDiagram
    class Customer {
        +String name
        +List<Transaction> purchaseHistory
    }

    class FoodItem {
        +String name
        +double price
        +String category
        +int popularityRating
    }

    class ItemCollection {
        +List<FoodItem> items
        +List<FoodItem> filterByCategory(String category)
    }

    class Transaction {
        +Customer customer
        +List<FoodItem> items
        +double totalCost
        +double computeTotalCost()
    }

    Customer ||--o{ Transaction : purchaseHistory
    Transaction --> Customer : customer
    Transaction ||--o{ FoodItem : items
    ItemCollection ||--o{ FoodItem : items
```</content>
<parameter name="filePath">/Users/emilyz/Desktop/bytebites_tinker_activity/bytebites_design.md