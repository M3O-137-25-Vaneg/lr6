from purchase_analyzer import read_purchases, count_errors, write_report

if __name__ == "__main__":
    purchases = read_purchases('purchases.txt')
    errors = count_errors('purchases.txt')
    write_report(purchases, errors, 'report.txt')