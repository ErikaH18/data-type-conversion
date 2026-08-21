# Data Types and Type Conversion Practice Exercise

#Defining variables as strings
item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"  # 7.5% sales tax

# Convert prices into float and quantities to int
item1_price1 = float(item1_price)
item1_qty1 = int(item1_qty)

item2_price2 = float(item2_price)
item2_qty2 = int(item2_qty)

item3_price3 = float(item3_price)
item3_qty3 = int(item3_qty)

tax_rate1 = float(tax_rate)

# Calculations
# Each item price * quantity

item1_subtotal = item1_price1 * item1_qty1
item2_subtotal = item2_price2 * item2_qty2
item3_subtotal = item3_price3 * item3_qty3

# Calculate Subtotal
subtotal = item1_subtotal + item2_subtotal + item3_subtotal

# Calculate Tax and Grand Total
tax = subtotal * tax_rate1
total = subtotal + tax

# Print formatted receipt

print("=" * 40)
# using .center() to center header with border
print("STORE RECEIPT".center(40))
print("=" * 40)

#using :.2f to display dollar amounts properly
print(f"{item1_name:<16} ${item1_price1:>4.2f} x {item1_qty1:<7} ${item1_subtotal:>4.2f}")

print(f"{item2_name:<16} ${item2_price2:>3.2f} x {item2_qty2:<7} ${item2_subtotal:>4.2f}")

print(f"{item3_name:<16} ${item3_price3:>3.2f} x {item3_qty3:<6} ${item3_subtotal:>4.2f}")

print("-" * 40)
# Using :<32 to align columns
print(f"{'Subtotal:':<32} ${subtotal:.2f}")
print(f"{'Tax (7.5%):':<32} ${tax:.2f}")

print("=" * 40)
print(f"{'TOTAL:':<32} ${total:.2f}")
print("=" * 40)