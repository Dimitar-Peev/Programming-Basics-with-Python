days = int(input())

total_money = 0
won_days = 0

for _ in range(days):
    daily_money = 0
    wins = 0
    losses = 0
    sport = input()

    while sport != "Finish":
        result = input()

        if result == "win":
            wins += 1
            daily_money += 20
        else:
            losses += 1

        sport = input()

    if wins > losses:
        daily_money = daily_money * 1.10
        won_days += 1

    total_money += daily_money

if won_days > days / 2:
    total_money = total_money * 1.20
    print(f"You won the tournament! Total raised money: {total_money:.2f}")
else:
    print(f"You lost the tournament! Total raised money: {total_money:.2f}")