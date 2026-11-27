from datetime import datetime

dates = ['15.03.2024', '01.01.2025', '09.05.2023', '20.11.2024']
parse = lambda value: datetime.strptime(value, '%d.%m.%Y')
print('Исходные даты:', dates)
print('Год-месяц-день:', list(map(lambda value: parse(value).strftime('%Y-%m-%d'), dates)))
print('Весенние даты:', list(filter(lambda value: parse(value).month in (3, 4, 5), dates)))
print('По времени:', sorted(dates, key=lambda value: parse(value)))
print('По месяцу:', sorted(dates, key=lambda value: (parse(value).month, parse(value).day)))
difference = lambda first, second: abs((parse(first) - parse(second)).days)
print('Дней между первыми датами:', difference(dates[0], dates[1]))
