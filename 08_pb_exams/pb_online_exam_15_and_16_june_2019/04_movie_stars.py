budget = float(input())

actor = input()

while actor != "ACTION":
    if len(actor) > 15:
        salary = budget * 0.20
    else:
        salary = float(input())

    budget -= salary

    if budget < 0:
        print(f"We need {abs(budget):.2f} leva for our actors.")
        break

    actor = input()
else:
    print(f"We are left with {budget:.2f} leva.")