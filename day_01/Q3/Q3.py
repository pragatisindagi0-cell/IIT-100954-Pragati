
import csv

total_rows = 0
above_500 = 0
total_price = 0
total_quantity = 0
products = []

# Read CSV file
with open("Products.csv", "r", encoding="utf-8-sig") as file:

    reader = csv.reader(file)

    # Read header
    header = next(reader)
    header = [col.strip().lower() for col in header]

    print("CSV Columns:", header)

    # Read each row
    for data in reader:

        row = dict(zip(header, data))

        products.append(row)

        total_rows += 1

        price = float(row["price"])
        quantity = int(row["quantity"])

        total_price += price
        total_quantity += quantity

        if price > 500:
            above_500 += 1

        # Print each product
        print(
            "Product:", row["productname"],
            "| Category:", row["category"],
            "| Price:", price,
            "| Quantity:", quantity
        )

# Calculate average price
if total_rows > 0:
    average_price = total_price / total_rows
else:
    average_price = 0

# Display summary
print("\n----- PRODUCT SUMMARY -----")

print("Total number of rows:", total_rows)
print("Products priced above 500:", above_500)
print("Average price:", average_price)
print("Total quantity in stock:", total_quantity)

# Search category
category = input("\nEnter category to search: ").strip()

print("\nProducts belonging to", category, ":")

found = False

for row in products:
    if row["category"].strip().lower() == category.lower():
        print(row["productname"])
        found = True

if not found:
    print("No products found.")
