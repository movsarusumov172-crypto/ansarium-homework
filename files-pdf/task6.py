from datetime import datetime

choice = input('1 — добавить сообщение, 2 — прочитать лог: ')
if choice == '1':
    message = input('Сообщение: ')
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open('log.txt', 'a', encoding='utf-8') as file:
        file.write(f'[{current_time}] {message}\n')
elif choice == '2':
    try:
        with open('log.txt', encoding='utf-8') as file:
            print(file.read(), end='')
    except FileNotFoundError:
        print('Лог ещё не создан')
else:
    print('Неизвестная команда')
