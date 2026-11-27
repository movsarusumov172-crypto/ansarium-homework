numbers = list(range(1, 11))
print(list(filter(lambda number: number % 2 == 0, numbers)))
print(list(map(lambda number: number ** 2, [1, 2, 3, 4, 5])))
words = ['apple', 'banana', 'cherry', 'date']
print(sorted(words, key=lambda word: len(word)))
