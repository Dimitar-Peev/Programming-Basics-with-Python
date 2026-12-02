strawberry_price = float(input())
banana_kg = float(input())
orange_kg = float(input())
raspberry_kg = float(input())
strawberry_kg = float(input())

raspberry_price = strawberry_price / 2
orange_price = raspberry_price * 0.60
banana_price = raspberry_price * 0.20

total = strawberry_price * strawberry_kg
total += banana_price * banana_kg
total += orange_price * orange_kg
total += raspberry_price * raspberry_kg

print(f"{total:.2f}")