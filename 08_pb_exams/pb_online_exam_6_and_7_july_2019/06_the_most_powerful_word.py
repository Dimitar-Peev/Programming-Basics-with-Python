best_word = ""
best_power = 0

word = input()

while word != "End of words":
    total = 0

    for char in word:
        total += ord(char)

    first_char = word[0].lower()

    if first_char in "aeiouy":
        total *= len(word)
    else:
        total //= len(word)

    if total > best_power:
        best_power = total
        best_word = word

    word = input()

print(f"The most powerful word is {best_word} - {best_power}")