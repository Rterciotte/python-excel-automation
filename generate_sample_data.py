import random
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

RAW_FOLDER = BASE_DIR / "data" / "raw"

RAW_FOLDER.mkdir(parents=True, exist_ok=True)

products = [
    "Laptop",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Headphones",
    "Printer"
]

categories = {
    "Laptop": "Electronics",
    "Keyboard": "Accessories",
    "Mouse": "Accessories",
    "Monitor": "Electronics",
    "Headphones": "Audio",
    "Printer": "Office"
}

regions = [
    "North",
    "South",
    "East",
    "West",
    None
]

customers = [
    "John Smith",
    "Maria Johnson",
    "Robert Brown",
    "Emily Davis",
    "Michael Wilson",
    "Sarah Taylor"
]


def dirty_product_name(product):

    variations = [
        product,
        product.lower(),
        product.upper(),
        f" {product} ",
        f"  {product.lower()}  "
    ]

    return random.choice(variations)


def dirty_customer_name(name):

    variations = [
        name,
        f" {name}",
        f"{name} ",
        f"  {name}  "
    ]

    return random.choice(variations)


def dirty_price(price):

    variations = [
        price,
        f"${price}",
        f"{price} USD",
        f" {price} "
    ]

    return random.choice(variations)


def dirty_date():

    formats = [
        "2026-01-05",
        "01/05/2026",
        "Jan 5 2026"
    ]

    return random.choice(formats)


def generate_file(filename, rows=150):

    data = []

    for i in range(rows):

        product = random.choice(products)

        quantity = random.randint(1, 10)

        unit_price = random.randint(50, 2500)

        total = quantity * unit_price

        order_id = f"ORD-{1000 + i}"

        row = {
            "Order ID": order_id,
            "Date": dirty_date(),
            "Customer Name": dirty_customer_name(
                random.choice(customers)
            ),
            "Product": dirty_product_name(product),
            "Category": categories[product],
            "Quantity": quantity,
            "Unit Price": dirty_price(unit_price),
            "Total Amount": total,
            "Region": random.choice(regions)
        }

        data.append(row)

        # INSERT DUPLICATES
        if random.random() < 0.08:
            data.append(row.copy())

    df = pd.DataFrame(data)

    output_path = RAW_FOLDER / filename

    df.to_excel(output_path, index=False)

    print(f"Generated: {output_path}")


generate_file("sales_raw_january.xlsx")
generate_file("sales_raw_february.xlsx")
generate_file("sales_raw_march.xlsx")

print("\nRAW sample datasets generated successfully!")