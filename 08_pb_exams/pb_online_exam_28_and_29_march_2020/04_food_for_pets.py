days = int(input())
total_food = float(input())

total_eaten = 0
dog_eaten = 0
cat_eaten = 0
biscuits = 0

for day in range(1, days + 1):
    dog = int(input())
    cat = int(input())

    day_eaten = dog + cat
    total_eaten += day_eaten
    dog_eaten += dog
    cat_eaten += cat

    if day % 3 == 0:
        biscuits += day_eaten * 0.10

biscuits = round(biscuits)
eaten_percent = total_eaten / total_food * 100
dog_percent = dog_eaten / total_eaten * 100
cat_percent = cat_eaten / total_eaten * 100

print(f"Total eaten biscuits: {biscuits}gr.")
print(f"{eaten_percent:.2f}% of the food has been eaten.")
print(f"{dog_percent:.2f}% eaten from the dog.")
print(f"{cat_percent:.2f}% eaten from the cat.")