palindrome_check = lambda text: text == text[::-1]
print(palindrome_check('radar'))
add = lambda first, second: first + second
print('Сумма:', add(5, 3))
words = ['cat', 'window', 'the', 'python']
print(list(filter(lambda word: len(word) > 3, words)))
numbers = [23, 45, 11, 67, 89]
print(sorted(numbers, key=lambda number: number % 10))
