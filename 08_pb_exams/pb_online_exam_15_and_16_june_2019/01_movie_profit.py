# 2
movie_name = input()
days = int(input())
tickets = int(input())
ticket_price = float(input())
cinema_percent = int(input())

total_income = days * tickets * ticket_price
cinema_share = total_income * cinema_percent / 100
studio_profit = total_income - cinema_share

print(f"The profit from the movie {movie_name} is {studio_profit:.2f} lv.")