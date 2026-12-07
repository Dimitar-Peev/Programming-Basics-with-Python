capacity = int(input())

seats_left = capacity
income = 0
ticketPrice = 5

people = input()

while people != "Movie time!":
    people = int(people)

    if people > seats_left:
        print("The cinema is full.")
        break

    seats_left -= people
    bill = people * ticketPrice

    if people % 3 == 0:
        bill -= 5

    income += bill

    people = input()
else:
    print(f"There are {seats_left} seats left in the cinema.")

print(f"Cinema income - {income} lv.")