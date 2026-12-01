guests = int(input())
couvert_price = float(input())
budget = float(input())

if guests >= 10 and guests <= 15:
    discount = 0.15
elif guests > 15 and guests <= 20:
    discount = 0.20
elif guests > 20:
    discount = 0.25
else:
    discount = 0

couvert_total = guests * couvert_price * (1 - discount)
cake = budget * 0.10
total = couvert_total + cake

if budget >= total:
    left = budget - total
    print(f"It is party time! {left:.2f} leva left.")
else:
    needed = total - budget
    print(f"No party! {needed:.2f} leva needed.")