# FODS Lab - Slot C - Experiment 2: Average price of products sold
# AKKISETTY VIVEK - 192425260
import os
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Experiment 2: Average price of products sold")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

sales = np.array([[120, 135, 128],      # each row = one product
                  [250, 240, 260],
                  [90, 95, 100]])
print(sales)
print("Average price of each product:", np.round(sales.mean(axis=1), 2))
print("Overall average price:", round(sales.mean(), 2))
