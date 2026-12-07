movie = input()
package = input()
tickets = int(input())

price = 0

if movie == "John Wick":
    if package == "Drink":
        price = 12
    elif package == "Popcorn":
        price = 15
    elif package == "Menu":
        price = 19
elif movie == "Star Wars":
    if package == "Drink":
        price = 18
    elif package == "Popcorn":
        price = 25
    elif package == "Menu":
        price = 30
elif movie == "Jumanji":
    if package == "Drink":
        price = 9
    elif package == "Popcorn":
        price = 11
    elif package == "Menu":
        price = 14

total = price * tickets

if movie == "Star Wars" and tickets >= 4:
    total *= 0.70
elif movie == "Jumanji" and tickets == 2:
    total *= 0.85

print(f"Your bill is {total:.2f} leva.")