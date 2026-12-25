n = int(input())

for row in range(1, n + 1):
    print(" " * (n - row) + "*" + " *" * (row - 1))

for row in range(1, n):
    print(" " * row + "*" + " *" * (n - row - 1))