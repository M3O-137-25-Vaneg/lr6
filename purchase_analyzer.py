import csv
from typing import *

def read_purchases(path: str) -> List[Dict]:
    valid_purchases = []
    with open(path, 'r') as file:
        reader = csv.reader(file, delimiter=';')
        for row in reader:
            if len(row) != 5:
                continue
            try:
                date, category, name, price, qty = row
                price = float(price)
                qty = int(qty)
                if price < 0 or qty < 0:
                    continue
                valid_purchases.append({
                    'date': date,
                    'category': category,
                    'name': name,
                    'price': price,
                    'qty': qty
                })
            except (ValueError, TypeError):
                continue
    return valid_purchases

def count_errors(path: str) -> int:
    errors = 0
    with open(path, 'r') as file:
        reader = csv.reader(file, delimiter=';')
        for row in reader:
            if len(row) != 5:
                errors += 1
                continue
            try:
                date, category, name, price, qty = row
                price = float(price)
                qty = int(qty)
                if price < 0 or qty < 0:
                    errors += 1
            except (ValueError, TypeError):
                errors += 1
    return errors

def total_spent(purchases: List[Dict]) -> float:
    return sum(purchase['price'] * purchase['qty'] for purchase in purchases)

def spent_by_category(purchases: List[Dict]) -> Dict:
    category_sums = {}
    for purchase in purchases:
        category = purchase['category']
        amount = purchase['price'] * purchase['qty']
        if category in category_sums:
            category_sums[category] += amount
        else:
            category_sums[category] = amount
    return category_sums

def top_n_expensive(purchases: List[Dict], n: int = 3) -> List[Dict]:
    return sorted(purchases, key=lambda x: x['price'] * x['qty'], reverse=True)[:n]

def write_report(purchases: List[Dict], errors: int, out_path: str):
    with open(out_path, 'w') as file:
        file.write(f"Total valid purchases: {len(purchases)}\n")
        file.write(f"Total errors: {errors}\n")
        file.write(f"Total spent: {total_spent(purchases):.2f}\n")
        file.write("Spent by category:\n")
        for category, amount in spent_by_category(purchases).items():
            file.write(f"{category}: {amount:.2f}\n")
        file.write("Top 3 expensive purchases:\n")
        for purchase in top_n_expensive(purchases):
            file.write(f"{purchase['name']}: {purchase['price'] * purchase['qty']:.2f}\n")