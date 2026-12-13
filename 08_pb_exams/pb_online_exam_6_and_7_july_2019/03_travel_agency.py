city = input()
package = input()
vip = input()
days = int(input())

if days < 1:
    print("Days must be positive number!")
else:
    price = 0
    valid = True

    if city == "Bansko" or city == "Borovets":
        if package == "withEquipment":
            price = 100
            if vip == "yes":
                price *= 0.90
        elif package == "noEquipment":
            price = 80
            if vip == "yes":
                price *= 0.95
        else:
            valid = False
    elif city == "Varna" or city == "Burgas":
        if package == "withBreakfast":
            price = 130
            if vip == "yes":
                price *= 0.88
        elif package == "noBreakfast":
            price = 100
            if vip == "yes":
                price *= 0.93
        else:
            valid = False
    else:
        valid = False

    if not valid:
        print("Invalid input!")
    else:
        if days > 7:
            days -= 1

        total = price * days
        print(f"The price is {total:.2f}lv! Have a nice time!")