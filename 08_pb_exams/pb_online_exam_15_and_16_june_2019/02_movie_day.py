shooting_time = int(input())
scenes = int(input())
scene_duration = int(input())

preparation = shooting_time * 0.15
total_needed = preparation + scenes * scene_duration

if shooting_time >= total_needed:
    left = round(shooting_time - total_needed)
    print(f"You managed to finish the movie on time! You have {left} minutes left!")
else:
    needed = round(total_needed - shooting_time)
    print(f"Time is up! To complete the movie you need {needed} minutes.")