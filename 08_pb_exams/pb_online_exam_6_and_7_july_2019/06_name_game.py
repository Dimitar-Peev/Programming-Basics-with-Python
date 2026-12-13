winner_name = ""
winner_points = 0

name = input()

while name != "Stop":
    points = 0

    for char in name:
        number = int(input())

        if number == ord(char):
            points += 10
        else:
            points += 2

    if points >= winner_points:
        winner_points = points
        winner_name = name

    name = input()

print(f"The winner is {winner_name} with {winner_points} points!")