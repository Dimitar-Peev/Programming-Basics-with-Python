start = int(input())
end = int(input())

start_str = str(start)
end_str = str(end)

for d1 in range(int(start_str[0]), int(end_str[0]) + 1):
    if d1 % 2 == 0:
        continue
    for d2 in range(int(start_str[1]), int(end_str[1]) + 1):
        if d2 % 2 == 0:
            continue
        for d3 in range(int(start_str[2]), int(end_str[2]) + 1):
            if d3 % 2 == 0:
                continue
            for d4 in range(int(start_str[3]), int(end_str[3]) + 1):
                if d4 % 2 == 0:
                    continue
                print(f"{d1}{d2}{d3}{d4}", end=" ")