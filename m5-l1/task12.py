from datetime import date

try:
    year = int(input('Введите год рождения: '))
    current_year = date.today().year
    if year > current_year:
        raise ValueError('Вы из будущего')
    if year < 1900:
        raise ValueError('Некорректный год рождения')
except ValueError as error:
    print('Ошибка:', error)
else:
    print('Разница между текущим годом и годом рождения:', current_year - year)
finally:
    print('Спасибо за использование калькулятора!')
