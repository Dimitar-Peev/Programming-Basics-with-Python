easter_breads = int(input())

best_baker = ""
best_points = 0

for _ in range(easter_breads):
    baker_name = input()
    total_points = 0

    command = input()

    while command != "Stop":
        score = int(command)
        total_points += score
        command = input()

    print(f"{baker_name} has {total_points} points.")

    if total_points > best_points:
        best_points = total_points
        best_baker = baker_name
        print(f"{baker_name} is the new number 1!")

print(f"{best_baker} won competition with {best_points} points!")
