students = [
    {'name': 'Анна', 'age': 22, 'grade': 4.5},
    {'name': 'Иван', 'age': 20, 'grade': 3.8},
    {'name': 'Мария', 'age': 21, 'grade': 4.9},
    {'name': 'Петр', 'age': 23, 'grade': 4.2},
    {'name': 'Ольга', 'age': 19, 'grade': 4.7},
]
print('По возрасту:', sorted(students, key=lambda student: student['age']))
print('По оценке:', sorted(students, key=lambda student: student['grade'], reverse=True))
print('Старше 20:', list(filter(lambda student: student['age'] > 20, students)))
