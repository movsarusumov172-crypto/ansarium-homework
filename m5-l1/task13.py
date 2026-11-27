students = {'Иван': '85', 'Мария': '92', 'Алексей': 'не сдал', 'Ольга': '78', 'Сергей': ''}
grades = []
for name, value in students.items():
    try:
        try:
            grade = float(value)
        except ValueError as error:
            raise ValueError('невозможно преобразовать в число') from error
    except ValueError as error:
        print(f'{name}: {value} (ошибка: {error})')
    else:
        grades.append(grade)
        print(f'{name}: {grade:g} (успешно)')
if grades:
    print('Средний балл:', sum(grades) / len(grades))
else:
    print('Нет корректных оценок')
