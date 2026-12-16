# 3
minutes = int(input())
walks = int(input())
calories = int(input())

burned = minutes * walks * 5
needed = calories * 0.5

if burned >= needed:
    print(f"Yes, the walk for your cat is enough. Burned calories per day: {burned}.")
else:
    print(f"No, the walk for your cat is not enough. Burned calories per day: {burned}.")