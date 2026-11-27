import string

text = 'Lambda functions are anonymous functions defined with the lambda keyword'
words = text.split()
print('Длиннее 5:', list(filter(lambda word: len(word) > 5, words)))
print('Очищенные:', list(map(lambda word: word.lower().strip(string.punctuation), words)))
print('По алфавиту:', sorted(words, key=lambda word: word.lower()))
print('Самое длинное:', max(words, key=lambda word: len(word)))
