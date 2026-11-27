import random

secret = random.randint(1, 50)
attempts = 0
try:
    while attempts < 7:
        answer = input(f'Число от 1 до 50 (осталось {7 - attempts}) или выход: ').strip()
        if answer.lower() == 'выход':
            print('Игра прервана. Загаданное число:', secret)
            break
        attempts += 1
        try:
            number = int(answer)
            if not 1 <= number <= 50:
                raise ValueError('Число вне диапазона')
        except ValueError as error:
            print('Ошибка:', error)
        else:
            if number == secret:
                print('Угадали!')
                break
            print('Загаданное число больше' if number < secret else 'Загаданное число меньше')
        finally:
            print('Попыток сделано:', attempts)
    else:
        print('Попытки закончились. Загаданное число:', secret)
finally:
    print('Статистика: сделано попыток:', attempts)
