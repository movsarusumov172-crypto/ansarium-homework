name = input('Имя: ').strip()
date = input('Дата: ').strip()
with open('guest_book.txt', 'a', encoding='utf-8') as file:
    file.write(f'{name} - {date}\n')
