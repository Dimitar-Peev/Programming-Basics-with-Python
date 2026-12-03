term = input()
type_contract = input()
internet = input()
months = int(input())

price = 0

if term == "one":
    if type_contract == "Small":
        price = 9.98
    elif type_contract == "Middle":
        price = 18.99
    elif type_contract == "Large":
        price = 25.98
    elif type_contract == "ExtraLarge":
        price = 35.99
elif term == "two":
    if type_contract == "Small":
        price = 8.58
    elif type_contract == "Middle":
        price = 17.09
    elif type_contract == "Large":
        price = 23.59
    elif type_contract == "ExtraLarge":
        price = 31.79

if internet == "yes":
    if price <= 10.00:
        price += 5.50
    elif price <= 30.00:
        price += 4.35
    else:
        price += 3.85

total = price * months

if term == "two":
    total *= 0.9625

print(f"{total:.2f} lv.")
