over_20_price = float(input())
weight = float(input())
days = int(input())
bags = int(input())

if weight < 10:
    bag_price = over_20_price * 0.20
elif weight <= 20:
    bag_price = over_20_price * 0.50
else:
    bag_price = over_20_price

if days > 30:
    bag_price *= 1.10
elif days >= 7:
    bag_price *= 1.15
else:
    bag_price *= 1.40

total = bag_price * bags

print(f"The total price of bags is: {total:.2f} lv. ")