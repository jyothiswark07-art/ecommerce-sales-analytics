import random
import pandas as pd
from datetime import datetime, timedelta

RANDOM_SEED = 42
random.seed(RANDOM_SEED)

N_ROWS = 1000

PRODUCTS_CATEGORIES = {
    "Wireless Headphones": "Electronics",
    "Smart Watch": "Electronics",
    "Bluetooth Speaker": "Electronics",
    "Coffee Maker": "Home & Kitchen",
    "Desk Lamp": "Home & Kitchen",
    "Blender": "Home & Kitchen",
    "Running Shoes": "Clothing",
    "Cotton T-Shirt": "Clothing",
    "Backpack": "Clothing",
    "Yoga Mat": "Sports & Outdoors",
    "Water Bottle": "Sports & Outdoors",
    "Camping Lantern": "Sports & Outdoors",
    "Board Game": "Toys & Games",
    "Puzzle Set": "Toys & Games",
    "Building Set": "Toys & Games"
}

PRODUCT_PRICES = {
    "Wireless Headphones": 2999.0,
    "Smart Watch": 6999.0,
    "Bluetooth Speaker": 1999.0,
    "Coffee Maker": 5299.0,
    "Desk Lamp": 1199.0,
    "Blender": 3999.0,
    "Running Shoes": 3499.0,
    "Cotton T-Shirt": 899.0,
    "Backpack": 1499.0,
    "Yoga Mat": 1499.0,
    "Water Bottle": 499.0,
    "Camping Lantern": 1299.0,
    "Board Game": 1499.0,
    "Puzzle Set": 499.0,
    "Building Set": 3999.0
}

PAYMENT_METHODS = [
    "Credit Card",
    "Debit Card",
    "UPI",
    "Net Banking",
    "Cash on Delivery"
]

REGIONS = ["North", "South", "East", "West", "Central"]

POSSIBLE_DISCOUNTS = [0.0, 0.05, 0.10, 0.15, 0.20]
DISCOUNT_WEIGHTS = [0.6, 0.15, 0.15, 0.07, 0.03]  # most orders have no discount

START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2026, 9, 30)
TOTAL_DAYS = (END_DATE - START_DATE).days

def random_date():
    offset_days = random.randint(0, TOTAL_DAYS)
    d = START_DATE + timedelta(days=offset_days)
    # Keep date format as YYYY-MM-DD (ISO) which is easy to parse in analysis tools
    return d.date().isoformat()

rows = []
for i in range(1, N_ROWS + 1):
    order_id = f"ORD-{i:06d}"
    order_date = random_date()
    customer_id = f"CUS-{random.randint(1, 9999):04d}"

    product = random.choice(list(PRODUCTS_CATEGORIES.keys()))
    category = PRODUCTS_CATEGORIES[product]

    quantity = random.choices([1, 2, 3, 4, 5], weights=[60, 20, 10, 6, 4])[0]

    base_price = PRODUCT_PRICES[product]
    jitter = random.uniform(-0.10, 0.10)
    unit_price = round(base_price * (1 + jitter), 2)

    discount = random.choices(POSSIBLE_DISCOUNTS, weights=DISCOUNT_WEIGHTS)[0]

    payment_method = random.choice(PAYMENT_METHODS)
    region = random.choice(REGIONS)

    sales = round(quantity * unit_price * (1 - discount), 2)

    rows.append({
        "Order_ID": order_id,
        "Order_Date": order_date,
        "Customer_ID": customer_id,
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Discount": discount,
        "Payment_Method": payment_method,
        "Region": region,
        "Sales": sales
    })

df = pd.DataFrame(rows)

expected_columns = ["Order_ID", "Order_Date", "Customer_ID", "Product", "Category",
                    "Quantity", "Unit_Price", "Discount", "Payment_Method", "Region", "Sales"]

validation_passed = True
messages = []

if df.shape[0] != N_ROWS:
    validation_passed = False
    messages.append(f"Row count mismatch: expected {N_ROWS} rows but got {df.shape[0]}")
else:
    messages.append(f"Row count OK: {df.shape[0]} rows")

missing_cols = [c for c in expected_columns if c not in df.columns]
if missing_cols:
    validation_passed = False
    messages.append(f"Missing expected columns: {missing_cols}")
else:
    messages.append("All expected columns present")

dupe_count = df["Order_ID"].duplicated().sum()
if dupe_count > 0:
    validation_passed = False
    messages.append(f"Duplicate Order_ID values found: {dupe_count} duplicates")
else:
    messages.append("No duplicate Order_ID values")

output_path = "data/ecommerce_sales.csv"

try:
    df.to_csv(output_path, index=False)
    messages.append(f"Saved synthetic dataset to {output_path}")
except Exception as e:
    validation_passed = False
    messages.append(f"Failed to save CSV: {e}")

print("\nSYNTHETIC E-COMMERCE SALES DATASET GENERATOR — REPORT")
print("This dataset is synthetic and intended for learning and portfolio use only.")
print("Do not present it as real company data.")
print("Random seed used:", RANDOM_SEED)
print("\nValidation results:")
for m in messages:
    print(" -", m)

if validation_passed:
    print("\nAll validations passed. You're ready to use data/ecommerce_sales.csv for analysis.")
else:
    print("\nOne or more validations failed. See messages above and fix the issues before proceeding.")

