try:
    with open('данные.txt', 'r', encoding='utf-8') as file:
        print(file.read())
except FileNotFoundError:
    print('Файл данные.txt не найден')
