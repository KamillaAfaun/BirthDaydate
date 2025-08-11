import datetime

# 1. Ввод даты рождения
day = int(input("Введите день рождения: "))
month = int(input("Введите месяц рождения: "))
year = int(input("Введите год рождения: "))

# 2. День недели
def get_weekday(d, m, y):
    days = ["Понедельник", "Вторник", "Среда", "Четверг",
            "Пятница", "Суббота", "Воскресенье"]
    date = datetime.date(y, m, d)
    return days[date.weekday()]

# 3. Високосный год
def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

# 4. Возраст
def get_age(d, m, y):
    today = datetime.date.today()
    birthday = datetime.date(y, m, d)
    age = today.year - y
    if (today.month, today.day) < (m, d):
        age -= 1
    return age

# 5. Цифры табло
digit_star_map = {
    "0": [" *** ", "*   *", "*   *", "*   *", " *** "],
    "1": ["  *  ", " **  ", "  *  ", "  *  ", " *** "],
    "2": [" *** ", "    *", " *** ", "*    ", "*****"],
    "3": ["**** ", "    *", " *** ", "    *", "**** "],
    "4": ["*   *", "*   *", "*****", "    *", "    *"],
    "5": ["*****", "*    ", "**** ", "    *", "**** "],
    "6": [" *** ", "*    ", "**** ", "*   *", " *** "],
    "7": ["*****", "    *", "   * ", "  *  ", " *   "],
    "8": [" *** ", "*   *", " *** ", "*   *", " *** "],
    "9": [" *** ", "*   *", " ****", "    *", " *** "],
    " ": ["     ", "     ", "     ", "     ", "     "],
}

def print_star_date(d, m, y):
    date_str = f"{d:02d} {m:02d} {y}"
    rows = ["", "", "", "", ""]
    for char in date_str:
        for i in range(5):
            rows[i] += digit_star_map.get(char, digit_star_map[" "])[i] + "  "
    for row in rows:
        print(row)

# Вывод информации
print(f"\nДата рождения: {day:02d}.{month:02d}.{year}")
print("День недели:", get_weekday(day, month, year))
print("Високосный год?" , "Да" if is_leap(year) else "Нет")
print("Возраст:", get_age(day, month, year), "лет")

print("\nДата на табло:")
print_star_date(day, month, year)
