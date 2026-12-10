a1 = int(input())
a2 = int(input())
n = int(input())

for first in range(a1, a2):
    for second in range(1, n):
        for third in range(1, n // 2):
            fourth = ord(chr(first))

            if fourth % 2 != 0 and (second + third + fourth) % 2 != 0:
                print(f"{chr(first)}-{second}{third}{fourth}")