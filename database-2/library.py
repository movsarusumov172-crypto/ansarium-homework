import sqlite3


def create_tables(connection: sqlite3.Connection) -> None:
    connection.executescript('''
        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            publication_year INTEGER NOT NULL
        );
        CREATE TABLE IF NOT EXISTS authors (
            author_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS book_authors (
            book_id INTEGER NOT NULL REFERENCES books(book_id),
            author_id INTEGER NOT NULL REFERENCES authors(author_id),
            PRIMARY KEY (book_id, author_id)
        );
    ''')


def add_book(connection: sqlite3.Connection) -> None:
    title = input('Название книги: ')
    year = int(input('Год издания: '))
    with connection:
        cursor = connection.execute(
            'INSERT INTO books (title, publication_year) VALUES (?, ?)', (title, year)
        )
    print('Книга добавлена. ID:', cursor.lastrowid)


def add_author(connection: sqlite3.Connection) -> None:
    first_name = input('Имя автора: ')
    last_name = input('Фамилия автора: ')
    with connection:
        cursor = connection.execute(
            'INSERT INTO authors (first_name, last_name) VALUES (?, ?)', (first_name, last_name)
        )
    print('Автор добавлен. ID:', cursor.lastrowid)


def link_book_author(connection: sqlite3.Connection) -> None:
    book_id = int(input('ID книги: '))
    author_id = int(input('ID автора: '))
    with connection:
        connection.execute(
            'INSERT INTO book_authors (book_id, author_id) VALUES (?, ?)', (book_id, author_id)
        )
    print('Связь добавлена')


def show_authors(connection: sqlite3.Connection) -> None:
    book_id = int(input('ID книги: '))
    rows = connection.execute('''
        SELECT authors.first_name, authors.last_name
        FROM authors JOIN book_authors ON authors.author_id = book_authors.author_id
        JOIN books ON books.book_id = book_authors.book_id
        WHERE books.book_id = ?
    ''', (book_id,)).fetchall()
    for row in rows:
        print(*row)
    if not rows:
        print('Авторы не найдены')


def show_books(connection: sqlite3.Connection) -> None:
    author_id = int(input('ID автора: '))
    rows = connection.execute('''
        SELECT books.title, books.publication_year
        FROM books JOIN book_authors ON books.book_id = book_authors.book_id
        JOIN authors ON authors.author_id = book_authors.author_id
        WHERE authors.author_id = ?
    ''', (author_id,)).fetchall()
    for row in rows:
        print(*row, sep=' | ')
    if not rows:
        print('Книги не найдены')


def main() -> None:
    with sqlite3.connect('library.db') as connection:
        connection.execute('PRAGMA foreign_keys = ON')
        create_tables(connection)
        actions = {'1': add_book, '2': add_author, '3': link_book_author,
                   '4': show_authors, '5': show_books}
        while True:
            print('\n1 — книга, 2 — автор, 3 — связать, 4 — авторы книги, 5 — книги автора')
            choice = input('Команда (0 — выход): ')
            if choice == '0':
                break
            action = actions.get(choice)
            if action is None:
                print('Неизвестная команда')
                continue
            try:
                action(connection)
            except (ValueError, sqlite3.Error) as error:
                print('Не удалось выполнить операцию:', error)


if __name__ == '__main__':
    main()
