# FODS Lab - Slot C - Experiment 3: Average price of houses with more than four bedrooms
# AKKISETTY VIVEK - 192425260
import os
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Experiment 3: Average price of houses with more than four bedrooms")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

house_data = np.loadtxt("data/house_data.csv", delimiter=",", skiprows=1)   # bedrooms, sqft, price
selected = house_data[house_data[:, 0] > 4]
print("Total houses:", len(house_data))
print("Houses with more than 4 bedrooms:", len(selected))
print("Their average sale price:", round(selected[:, 2].mean(), 2))
