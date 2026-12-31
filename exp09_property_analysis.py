# FODS Lab - Slot C - Experiment 9: Property data analysis
# AKKISETTY VIVEK - 192425260
import os
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Experiment 9: Property data analysis")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

property_data = pd.DataFrame({
    "property_id": [101, 102, 103, 104, 105, 106],
    "location": ["Chennai", "Bangalore", "Chennai", "Hyderabad", "Bangalore", "Hyderabad"],
    "bedrooms": [3, 5, 6, 2, 4, 5],
    "area_sqft": [1200, 2800, 3500, 900, 1800, 2600],
    "listing_price": [6500000, 18000000, 22000000, 4000000, 11000000, 14000000]})
print(property_data)
print("\nAverage price per location:\n", property_data.groupby("location")["listing_price"].mean())
print("\nProperties with more than 4 bedrooms:", (property_data["bedrooms"] > 4).sum())
print("\nLargest property:\n", property_data.loc[property_data["area_sqft"].idxmax()])
