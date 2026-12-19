capacity = float(input())

loaded = 0
count = 0
command = input()
loaded_suitcases = 0

while command != "End":
    volume = float(command)
    count += 1

    if count % 3 == 0:
        volume = volume * 1.10

    if volume > capacity - loaded:
        print("No more space!")
        break

    loaded += volume
    loaded_suitcases += 1
    command = input()
else:
    print("Congratulations! All suitcases are loaded!")

print(f"Statistic: {loaded_suitcases} suitcases loaded.")