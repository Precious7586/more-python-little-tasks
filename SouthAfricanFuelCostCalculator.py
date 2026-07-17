kilometers = float(input("How many kilometers will you drive? "))

price_per_liter = float(input("What is the current petrol price per litre? "))

liters_needed = kilometers / 10

total_cost = liters_needed * price_per_liter

total_cost = round(total_cost, 2)

print(f"this is the cost of your trip R{total_cost}")
