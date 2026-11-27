numbers = list(range(1, 11))
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
print('1.', even_numbers)

numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda number: number ** 2, numbers))
print('2.', squares)

words = ['apple', 'banana', 'cherry', 'date']
print('3.', sorted(words, key=lambda word: len(word)))

add = lambda first, second: first + second
print('4.', add(15, 20))

reverse = lambda word: word[::-1]
print('5.', list(map(reverse, ['hello', 'world', 'python'])))

larger = lambda first, second: first if first >= second else second
print('6.', [larger(5, 10), larger(8, 3), larger(12, 12)])

is_palindrome = lambda word: word == word[::-1]
print('7.', list(map(is_palindrome, ['radar', 'python', 'level'])))

word_count = lambda sentence: len(sentence.split())
print('8.', word_count('This is a simple sentence'))

triple = lambda number: number * 3
print('9.', list(map(triple, numbers)))

longer_than_five = lambda word: len(word) > 5
print('10.', any(map(longer_than_five, words)))
