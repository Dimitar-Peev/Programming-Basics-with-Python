target = float(input())

income = 0

cocktail = input()

while cocktail != "Party!":
    count = int(input())

    price = len(cocktail) * count

    if price % 2 != 0:
        price *= 0.75

    income += price

    if income >= target:
        print("Target acquired.")
        break

    cocktail = input()
else:
    needed = target - income
    print(f"We need {needed:.2f} leva more.")

print(f"Club income - {income:.2f} leva.")