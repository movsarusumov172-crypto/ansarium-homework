import sqlite3


def create_tables(connection: sqlite3.Connection) -> None:
    connection.executescript('''
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            hire_date TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS passports (
            passport_id INTEGER PRIMARY KEY,
            employee_id INTEGER NOT NULL UNIQUE REFERENCES employees(employee_id) ON DELETE CASCADE,
            passport_number TEXT NOT NULL,
            issue_date TEXT NOT NULL
        );
    ''')


def add_employee(connection: sqlite3.Connection) -> None:
    first_name = input('Имя: ')
    last_name = input('Фамилия: ')
    hire_date = input('Дата найма (ГГГГ-ММ-ДД): ')
    number = input('Номер паспорта: ')
    issue_date = input('Дата выдачи (ГГГГ-ММ-ДД): ')
    with connection:
        cursor = connection.execute(
            'INSERT INTO employees (first_name, last_name, hire_date) VALUES (?, ?, ?)',
            (first_name, last_name, hire_date),
        )
        connection.execute(
            'INSERT INTO passports (employee_id, passport_number, issue_date) VALUES (?, ?, ?)',
            (cursor.lastrowid, number, issue_date),
        )
    print('Сотрудник добавлен. ID:', cursor.lastrowid)


def show_employee(connection: sqlite3.Connection) -> None:
    employee_id = int(input('ID сотрудника: '))
    row = connection.execute('''
        SELECT employees.first_name, employees.last_name, employees.hire_date,
               passports.passport_number, passports.issue_date
        FROM employees JOIN passports ON employees.employee_id = passports.employee_id
        WHERE employees.employee_id = ?
    ''', (employee_id,)).fetchone()
    if row:
        print(*row, sep=' | ')
    else:
        print('Сотрудник не найден')


def update_passport(connection: sqlite3.Connection) -> None:
    employee_id = int(input('ID сотрудника: '))
    number = input('Новый номер паспорта: ')
    issue_date = input('Новая дата выдачи (ГГГГ-ММ-ДД): ')
    with connection:
        cursor = connection.execute('''
            UPDATE passports SET passport_number = ?, issue_date = ? WHERE employee_id = ?
        ''', (number, issue_date, employee_id))
    print('Данные обновлены' if cursor.rowcount else 'Сотрудник не найден')


def delete_employee(connection: sqlite3.Connection) -> None:
    employee_id = int(input('ID сотрудника: '))
    with connection:
        cursor = connection.execute('DELETE FROM employees WHERE employee_id = ?', (employee_id,))
    print('Сотрудник удалён' if cursor.rowcount else 'Сотрудник не найден')


def main() -> None:
    with sqlite3.connect('employees.db') as connection:
        connection.execute('PRAGMA foreign_keys = ON')
        create_tables(connection)
        actions = {'1': add_employee, '2': show_employee, '3': update_passport,
                   '4': delete_employee}
        while True:
            print('\n1 — добавить, 2 — найти, 3 — обновить паспорт, 4 — удалить')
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
