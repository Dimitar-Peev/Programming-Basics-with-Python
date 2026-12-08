series_name = input()
seasons = int(input())
episodes = int(input())
episode_duration = float(input())

episode_with_ads = episode_duration * 1.20
special_episode = episode_with_ads + 10

total = (episodes - 1) * episode_with_ads * seasons
total += special_episode * seasons

print(f"Total time needed to watch the {series_name} series is {int(total)} minutes.")