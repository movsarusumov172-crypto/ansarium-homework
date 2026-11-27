try:
    with open('цифры.txt', encoding='utf-8') as file:
        total = sum(int(line) for line in file)
    print('Сумма чисел:', total)
except FileNotFoundError:
    print('Файл цифры.txt не найден')
except ValueError:
    print('В файле есть строка, которая не является числом')
