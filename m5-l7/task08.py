factorial = lambda number: 1 if number == 0 else number * factorial(number - 1)
print('Факториалы:', list(map(factorial, range(6))))
is_power_of_two = lambda number: number > 0 and number & (number - 1) == 0
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 32]
print('Степени двойки:', list(filter(is_power_of_two, numbers)))
gcd = lambda first, second: abs(first) if second == 0 else gcd(second, first % second)
print('НОД(12, 18) =', gcd(12, 18))
print('НОД(35, 14) =', gcd(35, 14))
