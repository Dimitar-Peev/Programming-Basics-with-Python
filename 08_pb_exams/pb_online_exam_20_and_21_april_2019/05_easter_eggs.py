total_eggs = int(input())

red = 0
orange = 0
blue = 0
green = 0

for _ in range(total_eggs):
    color = input()

    if color == "red":
        red += 1
    elif color == "orange":
        orange += 1
    elif color == "blue":
        blue += 1
    elif color == "green":
        green += 1

max_count = red
max_color = "red"

if orange > max_count:
    max_count = orange
    max_color = "orange"
if blue > max_count:
    max_count = blue
    max_color = "blue"
if green > max_count:
    max_count = green
    max_color = "green"

print(f"Red eggs: {red}")
print(f"Orange eggs: {orange}")
print(f"Blue eggs: {blue}")
print(f"Green eggs: {green}")
print(f"Max eggs: {max_count} -> {max_color}")