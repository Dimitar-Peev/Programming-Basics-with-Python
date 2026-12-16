bitcoins = int(input())
yuans = float(input())
commission = float(input())

bitcoin_price_leva = 1168
dolar_price_leva = 1.76
euro_price_leva = 1.95

bitcoins_in_leva = bitcoins * bitcoin_price_leva
yuans_in_dollars = yuans * 0.15
yuans_in_leva = yuans_in_dollars * dolar_price_leva

total_leva = bitcoins_in_leva + yuans_in_leva
total_euro = total_leva / euro_price_leva

after_commission = total_euro * (1 - commission / 100)

print(f"{after_commission:.2f}")