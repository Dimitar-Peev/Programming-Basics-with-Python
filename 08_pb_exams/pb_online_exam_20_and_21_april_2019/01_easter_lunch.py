easter_breads = int(input())
eggs = int(input())
cookies = int(input())

easter_bread_price = 3.20
eggs_price = 4.35
cookies_price = 5.40
paint_price = 0.15

total = easter_breads * easter_bread_price
total += eggs * eggs_price
total += cookies * cookies_price

eggs = eggs * 12
total += eggs * paint_price

print(f"{total:.2f}")