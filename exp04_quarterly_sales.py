# FODS Lab - Slot C - Experiment 4: Total sales and percentage increase
# AKKISETTY VIVEK - 192425260
import os
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Experiment 4: Total sales and percentage increase")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

sales_data = np.array([150000, 175000, 190000, 225000])
total = np.sum(sales_data)
increase = (sales_data[3] - sales_data[0]) / sales_data[0] * 100
print("Quarterly sales:", sales_data)
print("Total sales for the year:", total)
print(f"Increase from Q1 to Q4: {increase:.2f}%")
