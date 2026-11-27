import random

secret_number = random.randint(1, 100)
while True:
    answer = input('Угадайте число от 1 до 100 или введите «выход»: ').strip()
    if answer.lower() == 'выход':
        break
    try:
        number = int(answer)
    except ValueError:
        print('Введите целое число')
        continue
    if not 1 <= number <= 100:
        print('Число должно быть от 1 до 100')
    elif number < secret_number:
        print('Загаданное число больше')
    elif number > secret_number:
        print('Загаданное число меньше')
    else:
        print('Угадали!')
        break
