# FODS Lab - Slot C - Experiment 8: Top 5 most sold products
# AKKISETTY VIVEK - 192425260
import os
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Experiment 8: Top 5 most sold products")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

sales = pd.DataFrame({"product": ["Laptop", "Mouse", "Keyboard", "Mouse", "Monitor", "USB",
                                  "Headset", "USB", "Laptop", "Webcam"],
                      "quantity": [3, 15, 8, 10, 4, 30, 6, 12, 2, 1]})
top = sales.groupby("product")["quantity"].sum().sort_values(ascending=False).head(5)
print("Top 5 products sold in the past month:")
print(top)
