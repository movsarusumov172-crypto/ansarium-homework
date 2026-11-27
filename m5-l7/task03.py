celsius_to_fahrenheit = lambda temperature: temperature * 9 / 5 + 32
print(list(map(celsius_to_fahrenheit, [0, 10, 20, 30, 40])))
numbers = range(2, 20)
primes = filter(lambda number: all(number % divisor != 0 for divisor in range(2, number)), numbers)
print(list(primes))
students = [
    {'name': 'Alice', 'age': 25, 'grade': 85},
    {'name': 'Bob', 'age': 22, 'grade': 90},
    {'name': 'Charlie', 'age': 25, 'grade': 80},
]
print(sorted(students, key=lambda student: (-student['age'], student['grade'])))
