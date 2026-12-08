best_movie = ""
best_score = 0
count = 0

movie = input()

while movie != "STOP":
    count += 1

    if count == 7:
        print("The limit is reached.")
        break

    score = 0
    length = len(movie)

    for char in movie:
        score += ord(char)
        if char.islower():
            score -= 2 * length
        elif char.isupper():
            score -= length

    if score > best_score:
        best_score = score
        best_movie = movie

    movie = input()

print(f"The best movie for you is {best_movie} with {best_score} ASCII sum.")