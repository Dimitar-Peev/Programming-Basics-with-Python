height = int(input())
width = int(input())
unpainted_percent = int(input())

total_area = 4 * height * width
paint_area = total_area * (100 - unpainted_percent) / 100
paint_area = int(paint_area) if paint_area == int(paint_area) else int(paint_area) + 1

painted = 0

command = input()
while "Tired!" != command:
    liters = int(command)
    painted += liters

    if painted > paint_area:
        extra = painted - paint_area
        print(f"All walls are painted and you have {extra} l paint left!")
        break
    elif painted == paint_area:
        print("All walls are painted! Great job, Pesho!")
        break

    command = input()

else:
    remaining = paint_area - painted
    print(f"{remaining} quadratic m left.")
