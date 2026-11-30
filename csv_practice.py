# Reflection
# 1. Python excels at automating repetitive tasks and processing massive datasets consistently without manual clicking, whereas Excel is more suited for smaller datasets and manual analysis.
# 2. A retail store could benefit from append mode in Python to log daily sales data into a single file, allowing for easy tracking and analysis over time without overwriting previous data. 
# Exercise 2
import csv
from datetime import datetime
with open("data/sales.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Exercise 3
with open("data/sales.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    header = next(reader)
    print(header)

    for row in reader:
        print(row)

# Exercise 4
with open("data/sales.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    header = next(reader)

    overall_revenue = 0.0

    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        line_total = price * quantity
        overall_revenue += line_total

        print(f"{product}: {quantity} units x ${price:.2f} = ${line_total:.2f}")

    print(f"Total Revenue: ${overall_revenue:.2f}")

# Exercise 5
total_rows = 0
written_rows = 0
with open("data/sales.csv", mode="r", newline="", encoding="utf-8") as infile, \
        open("data/cleaned.csv", mode="w", newline="", encoding="utf-8") as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    header = next(reader)
    writer.writerow(["Product", "Price", "Qty", "Total"])

    for row in reader:
        total_rows += 1
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])
        line_total = price * quantity

        if line_total > 100:
            writer.writerow([product, f"{price:.2f}", quantity, f"{line_total:.2f}"])
            written_rows += 1
print(f"Written {written_rows} rows out of {total_rows} original rows.")

# Exercise 6
with open("data/sales.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    overall_revenue = 0.0
    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        line_total = price * quantity
        overall_revenue += line_total
        print(f"{product}: {quantity} units x ${price:.2f} = ${line_total:.2f}")

print(f"Overall total revenue: ${overall_revenue:.2f}")

# Exercise 7
product_totals = {}
with open("data/sales.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        product = row["product"]
        line_total = float(row["price"]) * int(row["quantity"])

        product_totals[product] = product_totals.get(product, 0.0) + line_total

for product in sorted(product_totals):
    print(f"{product}: ${product_totals[product]:.2f}")

# Exercise 8
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("data/run_log.txt", mode="a", encoding="utf-8") as log_file:
    log_file.write(f"{timestamp} - Total Revenue: ${overall_revenue:.2f}\n")
