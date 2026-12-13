n = int(input())

hearthstone = 0
fortnite = 0
overwatch = 0
others = 0

for _ in range(n):
    game = input()

    if game == "Hearthstone":
        hearthstone += 1
    elif game == "Fornite":
        fortnite += 1
    elif game == "Overwatch":
        overwatch += 1
    else:
        others += 1

hearthstone_percent = hearthstone / n * 100
fortnite_percent = fortnite / n * 100
overwatch_percent = overwatch / n * 100
others_percent = others / n * 100

print(f"Hearthstone - {hearthstone_percent:.2f}%")
print(f"Fornite - {fortnite_percent:.2f}%")
print(f"Overwatch - {overwatch_percent:.2f}%")
print(f"Others - {others_percent:.2f}%")