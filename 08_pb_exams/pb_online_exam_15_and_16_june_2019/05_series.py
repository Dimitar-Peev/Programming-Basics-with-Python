budget = float(input())
series_count = int(input())

total = 0

for _ in range(series_count):
    series_name = input()
    series_price = float(input())

    if series_name == "Thrones":
        series_price *= 0.50
    elif series_name == "Lucifer":
        series_price *= 0.60
    elif series_name == "Protector":
        series_price *= 0.70
    elif series_name == "TotalDrama":
        series_price *= 0.80
    elif series_name == "Area":
        series_price *= 0.90

    total += series_price

if budget >= total:
    left = budget - total
    print(f"You bought all the series and left with {left:.2f} lv.")
else:
    needed = total - budget
    print(f"You need {needed:.2f} lv. more to buy the series!")