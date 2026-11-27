students = [
    {'name': 'Анна', 'age': 22, 'gpa': 4.5},
    {'name': 'Иван', 'age': 19, 'gpa': 3.8},
    {'name': 'Мария', 'age': 21, 'gpa': 4.9},
    {'name': 'Петр', 'age': 20, 'gpa': 4.2},
    {'name': 'Ольга', 'age': 23, 'gpa': 4.7},
]
selected = list(filter(lambda student: student['age'] > 20, students))
ordered = sorted(selected, key=lambda student: student['gpa'], reverse=True)
lines = map(lambda student: f"{student['name']} ({student['age']} лет): {student['gpa']}", ordered)
print(*lines, sep='\n')
