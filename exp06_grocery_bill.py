# FODS Lab - Slot C - Experiment 6: Grocery bill with discount and tax
# AKKISETTY VIVEK - 192425260
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def ask(prompt, default):          # press Enter to use the default
    return input(f"{prompt} [{default}]: ").strip() or str(default)

print("Experiment 6: Grocery bill with discount and tax")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

prices = [40.0, 25.0, 120.0]
quantities = [2, 4, 1]
discount = float(ask("Discount %", 10))
tax = float(ask("Tax %", 5))
subtotal = sum(p * q for p, q in zip(prices, quantities))
after_discount = subtotal * (1 - discount / 100)
total = after_discount * (1 + tax / 100)
print("Subtotal       :", subtotal)
print("After discount :", round(after_discount, 2))
print("Total with tax :", round(total, 2))
