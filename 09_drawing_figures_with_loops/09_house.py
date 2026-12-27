n = int(input())

roof_rows = (n + 1) // 2

for row in range(roof_rows):
    if n % 2 != 0:
        stars = 1
    else:
        stars = 2
    stars += row * 2
    dashes = (n - stars) // 2
    print("-" * dashes + "*" * stars + "-" * dashes)

for row in range(n // 2):
    print("|" + "*" * (n - 2) + "|")