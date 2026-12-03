budget = float(input())
fuel_liters = float(input())
day = input()

fuel_price = 2.10
guide_price = 100

total = fuel_liters * fuel_price + guide_price

if day == "Saturday":
    total *= 0.90
elif day == "Sunday":
    total *= 0.80

if budget >= total:
    left = budget - total
    print(f"Safari time! Money left: {left:.2f} lv. ")
else:
    needed = total - budget
    print(f"Not enough money! Money needed: {needed:.2f} lv.")