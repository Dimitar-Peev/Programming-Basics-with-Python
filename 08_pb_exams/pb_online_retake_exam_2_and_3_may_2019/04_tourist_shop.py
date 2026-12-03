budget = float(input())

products = 0
total_spent = 0

product_name = input()

while product_name != "Stop":
    product_price = float(input())

    products += 1

    if products % 3 == 0:
        product_price *= 0.50

    if product_price > budget:
        print("You don't have enough money!")
        print(f"You need {product_price - budget:.2f} leva!")
        break

    budget -= product_price
    total_spent += product_price

    product_name = input()
else:
    print(f"You bought {products} products for {total_spent:.2f} leva.")
