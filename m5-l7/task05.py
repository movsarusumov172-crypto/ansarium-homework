is_positive = lambda number: number > 0
numbers = [-5, 3, -2, 0, 8, -1, 10]
print('Положительные числа:', list(filter(is_positive, numbers)))
to_upper = lambda word: word.upper()
words = ['hello', 'world', 'python', 'lambda']
print('Слова в верхнем регистре:', list(map(to_upper, words)))
