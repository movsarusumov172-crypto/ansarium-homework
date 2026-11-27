try:
    with open('guest_book.txt', encoding='utf-8') as file:
        for line in file:
            print(line.strip())
except FileNotFoundError:
    print('Гостевая книга ещё не создана')
