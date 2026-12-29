# FODS Lab - Slot C - Experiment 5: Average fuel efficiency and improvement
# AKKISETTY VIVEK - 192425260
import os
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def ask(prompt, default):          # press Enter to use the default
    return input(f"{prompt} [{default}]: ").strip() or str(default)

print("Experiment 5: Average fuel efficiency and improvement")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

fuel_efficiency = np.array([25, 30, 28, 35, 40])     # miles per gallon
print("Fuel efficiency of models:", fuel_efficiency)
print("Average:", fuel_efficiency.mean(), "mpg")
a = int(ask("Old car model number (1-5)", 1)) - 1
b = int(ask("New car model number (1-5)", 4)) - 1
change = (fuel_efficiency[b] - fuel_efficiency[a]) / fuel_efficiency[a] * 100
print(f"Improvement from model {a+1} to model {b+1}: {change:.2f}%")
