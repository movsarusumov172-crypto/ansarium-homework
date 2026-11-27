while True:
    print('1 — добавить питомца, 2 — показать всех, 3 — выход')
    choice = input('Действие: ')
    if choice == '1':
        name = input('Имя: ').strip()
        species = input('Вид: ').strip()
        with open('питомцы.txt', 'a', encoding='utf-8') as file:
            file.write(f'Имя: {name}, Вид: {species}\n')
        print('Питомец добавлен')
    elif choice == '2':
        try:
            with open('питомцы.txt', encoding='utf-8') as file:
                for number, line in enumerate(file, 1):
                    print(f'{number}. {line.strip()}')
        except FileNotFoundError:
            print('Список питомцев пока пуст')
    elif choice == '3':
        break
    else:
        print('Неизвестная команда')
