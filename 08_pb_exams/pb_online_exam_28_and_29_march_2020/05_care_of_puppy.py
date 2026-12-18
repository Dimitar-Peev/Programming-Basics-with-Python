food_kg = int(input())
food_grams = food_kg * 1000

eaten = 0
command = input()

while command != "Adopted":
    eaten += int(command)
    command = input()

if eaten <= food_grams:
    print(f"Food is enough! Leftovers: {food_grams - eaten} grams.")
else:
    print(f"Food is not enough. You need {eaten - food_grams} grams more.")