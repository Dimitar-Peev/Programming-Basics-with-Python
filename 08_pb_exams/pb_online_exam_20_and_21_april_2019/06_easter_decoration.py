clients = int(input())

total_all = 0

for _ in range(clients):
    total_client = 0
    items = 0

    purchase = input()

    while purchase != "Finish":
        if purchase == "basket":
            total_client += 1.50
        elif purchase == "wreath":
            total_client += 3.80
        elif purchase == "chocolate bunny":
            total_client += 7.00

        items += 1
        purchase = input()

    if items % 2 == 0:
        total_client *= 0.80

    print(f"You purchased {items} items for {total_client:.2f} leva.")

    total_all += total_client

average = total_all / clients

print(f"Average bill per client is: {average:.2f} leva.")