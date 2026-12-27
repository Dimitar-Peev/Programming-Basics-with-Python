n = int(input())

stars = 1
dashes_out = (n - 1) // 2
dashes_in = n - 4


def repeat_string(to_repeat, count):
    text = ""
    for i in range(1, count + 1):
        text = text + to_repeat
    return text


if n % 2 == 0:
    for row in range(n // 2):
        print(repeat_string("-", dashes_out) +
              "*" +
              repeat_string("-", 2 * row) +
              "*" +
              repeat_string("-", dashes_out))
        dashes_out -= 1
    dashes_out = 1
    for row in range((n // 2) - 1):
        print(repeat_string("-", dashes_out) +
              "*" +
              repeat_string("-", dashes_in) +
              "*" +
              repeat_string("-", dashes_out))
        dashes_in -= 2
        dashes_out += 1
else:
    stars_two = 1
    if n == 1:
        stars_two = 0
    else:
        print(repeat_string("-", (n - 1) // 2) +
              repeat_string("*", stars_two) +
              repeat_string("-", (n - 1) // 2))
    for row in range(n // 2):
        print(repeat_string("-", dashes_out - 1) +
              "*" +
              repeat_string("-", 2 * row + 1) +
              "*" +
              repeat_string("-", dashes_out - 1))
        dashes_out -= 1
    for row in range(n // 2 - 1):
        print(repeat_string("-", row + 1) +
              "*" +
              repeat_string("-", dashes_in) +
              "*" +
              repeat_string("-", row + 1))
        dashes_in -= 2
        dashes_out += 1
    print(repeat_string("-", (n - 1) // 2) +
          "*" +
          repeat_string("-", (n - 1) // 2))