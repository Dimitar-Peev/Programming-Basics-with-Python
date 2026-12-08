budget = float(input())
destination = input()
season = input()
days = int(input())

price = 0

if destination == "Dubai":
    if season == "Winter":
        price = 45000
    elif season == "Summer":
        price = 40000
elif destination == "Sofia":
    if season == "Winter":
        price = 17000
    elif season == "Summer":
        price = 12500
elif destination == "London":
    if season == "Winter":
        price = 24000
    elif season == "Summer":
        price = 20250

total = price * days

if destination == "Dubai":
    total *= 0.70

if destination == "Sofia":
    total *= 1.25

if budget >= total:
    left = budget - total
    print(f"The budget for the movie is enough! We have {left:.2f} leva left!")
else:
    needed = total - budget
    print(f"The director needs {needed:.2f} leva more!")