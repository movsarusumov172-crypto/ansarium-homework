words = ['программирование', 'алгоритм', 'функция', 'переменная',
         'цикл', 'условие', 'список', 'словарь']
selected = list(filter(lambda word: 'ц' in word, words))
capitalized = list(map(lambda word: word.capitalize(), selected))
print('Исходные слова:', words)
print('С буквой ц:', selected)
print('С заглавной буквы:', capitalized)
print('По длине:', sorted(capitalized, key=lambda word: len(word)))
