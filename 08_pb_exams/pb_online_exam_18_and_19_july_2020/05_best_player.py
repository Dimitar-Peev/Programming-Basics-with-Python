best_player = ""
best_goals = 0

player = input()

while player != "END":
    goals = int(input())

    if goals > best_goals:
        best_goals = goals
        best_player = player

    if goals >= 10:
        break

    player = input()

print(f"{best_player} is the best player!")

if best_goals >= 3:
    print(f"He has scored {best_goals} goals and made a hat-trick !!!")
else:
    print(f"He has scored {best_goals} goals.")