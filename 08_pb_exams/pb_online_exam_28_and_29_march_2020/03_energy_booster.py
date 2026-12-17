fruit = input()
size = input()
count = int(input())

if fruit == "Watermelon":
    if size == "small":
        price = 56
    else:
        price = 28.70
elif fruit == "Mango":
    if size == "small":
        price = 36.66
    else:
        price = 19.60
elif fruit == "Pineapple":
    if size == "small":
        price = 42.10
    else:
        price = 24.80
else:
    if size == "small":
        price = 20
    else:
        price = 15.20

if size == "small":
    total = price * 2 * count
else:
    total = price * 5 * count

if 400 <= total <= 1000:
    total = total * 0.85
elif total > 1000:
    total = total * 0.50

print(f"{total:.2f} lv.")