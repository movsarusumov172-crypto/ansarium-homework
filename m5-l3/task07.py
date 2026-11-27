with open('моя_первая_программа.txt', 'w', encoding='utf-8') as file:
    file.write('Это моя первая программа для работы с файлами!')
with open('моя_первая_программа.txt', encoding='utf-8') as file:
    print(file.read())
