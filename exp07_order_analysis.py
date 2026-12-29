# FODS Lab - Slot C - Experiment 7: Customer order analysis
# AKKISETTY VIVEK - 192425260
import os
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Experiment 7: Customer order analysis")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

order_data = pd.DataFrame({
    "customer_id": [1, 2, 1, 3, 2, 1],
    "order_date": pd.to_datetime(["2026-01-05", "2026-01-08", "2026-02-10",
                                  "2026-02-15", "2026-03-01", "2026-03-20"]),
    "product_name": ["Pen", "Book", "Pen", "Bag", "Book", "Bag"],
    "order_quantity": [5, 2, 3, 1, 4, 2]})
print(order_data)
print("\nOrders per customer:\n", order_data.groupby("customer_id").size())
print("\nAverage quantity per product:\n", order_data.groupby("product_name")["order_quantity"].mean())
print("\nEarliest order:", order_data["order_date"].min().date())
print("Latest order  :", order_data["order_date"].max().date())
