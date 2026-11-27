import sqlite3


def main() -> None:
    with sqlite3.connect('ansar.db') as connection:
        connection.execute('PRAGMA foreign_keys = ON')
        connection.executescript('''
            CREATE TABLE IF NOT EXISTS teachers (
                teacher_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                surname TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS groups (
                group_id INTEGER PRIMARY KEY,
                group_name TEXT NOT NULL,
                count_students INTEGER NOT NULL CHECK (count_students >= 0),
                teacher_id INTEGER NOT NULL REFERENCES teachers(teacher_id)
            );
        ''')
        teachers = connection.execute('''
            SELECT teachers.teacher_id, teachers.name, teachers.surname, groups.group_name
            FROM teachers LEFT JOIN groups ON teachers.teacher_id = groups.teacher_id
            ORDER BY teachers.teacher_id
        ''').fetchall()
        print('Все преподаватели и их группы:')
        for teacher in teachers:
            print(*teacher, sep=' | ')
        teacher_id = int(input('Введите ID преподавателя: '))
        selected = connection.execute('''
            SELECT teachers.name, teachers.surname, groups.group_name
            FROM teachers LEFT JOIN groups ON teachers.teacher_id = groups.teacher_id
            WHERE teachers.teacher_id = ?
        ''', (teacher_id,)).fetchall()
        if not selected:
            print('Преподаватель не найден')
        for row in selected:
            print(*row, sep=' | ')


if __name__ == '__main__':
    main()
