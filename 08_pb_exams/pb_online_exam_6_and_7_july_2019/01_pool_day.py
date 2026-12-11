from math import ceil

people = int(input())
entry_fee = float(input())
sunbed_price = float(input())
umbrella_price = float(input())

entry_total = people * entry_fee
sunbeds = ceil(people * 0.75) * sunbed_price
umbrellas = ceil(people * 0.5) * umbrella_price

total = entry_total + sunbeds + umbrellas

print(f"{total:.2f} lv.")
