import pytest
from purchase_analyzer import *
from main_p import *

def test_read_purchases():
    purchases = read_purchases('purchases.txt')
    assert len(purchases) > 0
    assert all('date' in purchase and 'category' in purchase and 'name' in purchase and 'price' in purchase \
               and 'qty' in purchase for purchase in purchases)

def test_count_errors():
    errors = count_errors('purchases.txt')
    assert errors > 0

def test_total_spent():
    purchases = read_purchases('purchases.txt')
    total = total_spent(purchases)
    assert total > 0

def test_spent_by_category():
    purchases = read_purchases('purchases.txt')
    category_sums = spent_by_category(purchases)
    assert len(category_sums) > 0
    assert all(isinstance(amount, float) for amount in category_sums.values())

def test_top_n_expensive():
    purchases = read_purchases('purchases.txt')
    top_purchases = top_n_expensive(purchases)
    assert len(top_purchases) == 3
    assert all(isinstance(purchase['price'], float) and isinstance(purchase['qty'], int) for purchase in top_purchases)

def test_write_report():
    purchases = read_purchases('purchases.txt')
    errors = count_errors('purchases.txt')
    write_report(purchases, errors, 'report.txt')
    with open('report.txt', 'r') as file:
        content = file.read()
        assert "Total valid purchases" in content
        assert "Total errors" in content
        assert "Total spent" in content
        assert "Spent by category" in content
        assert "Top 3 expensive purchases" in content