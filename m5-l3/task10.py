import csv

filename = 'книги.csv'
while True:
    print('1 — добавить, 2 — поиск по автору, 3 — количество, 0 — выход')
    choice = input('Действие: ')
    if choice == '0':
        break
    if choice == '1':
        title = input('Название: ').strip()
        author = input('Автор: ').strip()
        year = input('Год прочтения: ').strip()
        with open(filename, 'a', encoding='utf-8', newline='') as file:
            csv.writer(file).writerow([title, author, year])
        continue
    if choice not in ('2', '3'):
        print('Неизвестная команда')
        continue
    try:
        with open(filename, encoding='utf-8', newline='') as file:
            books = list(csv.reader(file))
    except FileNotFoundError:
        print('Список книг пока пуст')
        continue
    if choice == '2':
        author = input('Автор: ').strip().casefold()
        for book in books:
            if len(book) == 3 and author in book[1].casefold():
                print(' — '.join(book))
    else:
        print('Прочитано книг:', len(books))
