import random

numbers = [random.randint(1, 1000) for _ in range(100)]
fibonacci = [1, 2]
while fibonacci[-1] + fibonacci[-2] <= 1000:
    fibonacci.append(fibonacci[-1] + fibonacci[-2])

primes = list(filter(
    lambda number: number > 1 and all(number % divisor for divisor in range(2, int(number ** 0.5) + 1)),
    numbers,
))
fibonacci_numbers = list(filter(lambda number: number in fibonacci, numbers))
perfect = list(filter(
    lambda number: number > 1 and sum(divisor for divisor in range(1, number)
                                      if number % divisor == 0) == number,
    numbers,
))
print('Числа:', numbers)
print('Простые:', primes)
print('Фибоначчи:', fibonacci_numbers)
print('Совершенные:', perfect)
print('Квадраты:', list(map(lambda number: number ** 2, numbers)))
print('Остатки от деления на 10:', list(map(lambda number: number % 10, numbers)))
print('По возрастанию:', sorted(numbers))
print('По последней цифре:', sorted(numbers, key=lambda number: number % 10))
print('Количество:', len(numbers), 'минимум:', min(numbers), 'максимум:', max(numbers))
print('Среднее:', sum(numbers) / len(numbers))
