def format_time(seconds):
    seconds_in_minute = 60
    seconds_in_hour = 60 * 60
    seconds_in_day = 24 * 60 * 60

    days, remainder = divmod(seconds, seconds_in_day)
    hours, remainder = divmod(remainder, seconds_in_hour)
    minutes, secs = divmod(remainder, seconds_in_minute)

    if days % 10 == 1 and days % 100 != 11:
        day_word = "день"
    elif 2 <= days % 10 <= 4 and (days % 100 < 10 or days % 100 >= 20):
        day_word = "дні"
    else:
        day_word = "днів"

    time_str = f"{str(hours).zfill(2)}:{str(minutes).zfill(2)}:{str(secs).zfill(2)}"

    return f"{days} {day_word}, {time_str}"


try:
    user_input = int(input("Введіть кількість секунд (від 0 до 8639999): "))

    if 0 <= user_input < 8640000:
        result = format_time(user_input)
        print(f"{user_input} -> {result}")
    else:
        print("Помилка: Число повинно бути в межах від 0 до 8639999.")
except ValueError:
    print("Помилка: Будь ласка, введіть ціле число.")