airline = input()
adult_tickets = int(input())
child_tickets = int(input())
adult_price = float(input())
service_fee = float(input())

child_price = adult_price * 0.30

adult_total = (adult_price + service_fee) * adult_tickets
child_total = (child_price + service_fee) * child_tickets

total = adult_total + child_total
profit = total * 0.20

print(f"The profit of your agency from {airline} tickets is {profit:.2f} lv.")