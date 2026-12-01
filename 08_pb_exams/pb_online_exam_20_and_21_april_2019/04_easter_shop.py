eggs_in_store = int(input())

sold_eggs = 0

command = input()

while command != "Close":
    quantity = int(input())

    if command == "Buy":
        if quantity > eggs_in_store:
            print("Not enough eggs in store!")
            print(f"You can buy only {eggs_in_store}.")
            break
        eggs_in_store -= quantity
        sold_eggs += quantity
    elif command == "Fill":
        eggs_in_store += quantity

    command = input()
else:
    print("Store is closed!")
    print(f"{sold_eggs} eggs sold.")