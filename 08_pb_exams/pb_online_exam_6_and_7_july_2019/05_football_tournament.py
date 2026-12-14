team_name = input()
games = int(input())

if games == 0:
    print(f"{team_name} hasn't played any games during this season.")
else:
    wins = 0
    draws = 0
    losses = 0
    points = 0

    for _ in range(games):
        result = input()

        if result == "W":
            wins += 1
            points += 3
        elif result == "D":
            draws += 1
            points += 1
        elif result == "L":
            losses += 1

    win_rate = wins / games * 100

    print(f"{team_name} has won {points} points during this season.")
    print("Total stats:")
    print(f"## W: {wins}")
    print(f"## D: {draws}")
    print(f"## L: {losses}")
    print(f"Win rate: {win_rate:.2f}%")