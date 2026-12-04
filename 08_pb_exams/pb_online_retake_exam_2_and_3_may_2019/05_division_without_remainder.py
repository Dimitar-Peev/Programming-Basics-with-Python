n = int(input())

count2 = 0
count3 = 0
count4 = 0

for _ in range(n):
    number = int(input())

    if number % 2 == 0:
        count2 += 1
    if number % 3 == 0:
        count3 += 1
    if number % 4 == 0:
        count4 += 1

p1 = count2 / n * 100
p2 = count3 / n * 100
p3 = count4 / n * 100

print(f"{p1:.2f}%")
print(f"{p2:.2f}%")
print(f"{p3:.2f}%")