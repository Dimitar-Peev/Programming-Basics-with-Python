budget = float(input())
nights = int(input())
price_per_night = float(input())
extra_percent = int(input())

if nights > 7:
    price_per_night *= 0.95

nights_total = nights * price_per_night
extra = budget * extra_percent / 100
total = nights_total + extra

if budget >= total:
    left = budget - total
    print(f"Ivanovi will be left with {left:.2f} leva after vacation.")
else:
    needed = total - budget
    print(f"{needed:.2f} leva needed.")