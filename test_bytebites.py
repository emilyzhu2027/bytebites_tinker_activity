import pytest
from models import FoodItem, ItemCollection, Customer, Transaction

# Fixtures
@pytest.fixture
def sample_food_items():
    return [
        FoodItem('Spicy Burger', 10.99, 'Main', 5),
        FoodItem('Large Soda', 2.50, 'Drinks', 4),
        FoodItem('Ice Cream', 3.00, 'Desserts', 3),
        FoodItem('Fries', 4.50, 'Sides', 4)
    ]

@pytest.fixture
def sample_customer():
    return Customer('Alice')

# Tests for FoodItem
def test_food_item_creation():
    item = FoodItem('Burger', 9.99, 'Main', 5)
    assert item.name == 'Burger'
    assert item.price == 9.99
    assert item.category == 'Main'
    assert item.popularity_rating == 5

def test_food_item_zero_price():
    item = FoodItem('Free Item', 0.0, 'Promo', 1)
    assert item.price == 0.0

# Tests for ItemCollection
def test_item_collection_creation(sample_food_items):
    collection = ItemCollection(sample_food_items)
    assert len(collection.items) == 4

def test_filter_by_category(sample_food_items):
    collection = ItemCollection(sample_food_items)
    drinks = collection.filter_by_category('Drinks')
    assert len(drinks) == 1
    assert drinks[0].name == 'Large Soda'

def test_filter_by_category_no_matches(sample_food_items):
    collection = ItemCollection(sample_food_items)
    non_existent = collection.filter_by_category('NonExistent')
    assert len(non_existent) == 0

def test_filter_by_category_empty_collection():
    collection = ItemCollection([])
    result = collection.filter_by_category('Any')
    assert len(result) == 0

# Tests for Customer
def test_customer_creation(sample_customer):
    assert sample_customer.name == 'Alice'
    assert sample_customer.purchase_history == []

def test_customer_add_transaction(sample_customer, sample_food_items):
    transaction = Transaction(sample_customer, sample_food_items[:2])
    sample_customer.purchase_history.append(transaction)
    assert len(sample_customer.purchase_history) == 1
    assert sample_customer.purchase_history[0].total_cost == 13.49

# Tests for Transaction
def test_transaction_creation(sample_customer, sample_food_items):
    transaction = Transaction(sample_customer, sample_food_items[:2])
    assert transaction.customer == sample_customer
    assert len(transaction.items) == 2
    assert transaction.total_cost == 13.49

def test_transaction_empty_items(sample_customer):
    transaction = Transaction(sample_customer, [])
    assert transaction.total_cost == 0.0

def test_transaction_single_item(sample_customer, sample_food_items):
    transaction = Transaction(sample_customer, [sample_food_items[0]])
    assert transaction.total_cost == 10.99

def test_transaction_compute_total_cost(sample_customer, sample_food_items):
    transaction = Transaction(sample_customer, sample_food_items)
    expected_total = sum(item.price for item in sample_food_items)
    assert transaction.total_cost == expected_total
