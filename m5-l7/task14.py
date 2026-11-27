from collections import Counter
import string

text = '''В маленьком городе рядом с рекой есть старая библиотека. Каждое утро её двери
открываются для читателей. Кто-то приходит за новой книгой, кто-то ищет материал для учёбы,
а кто-то просто хочет провести время в тишине. Библиотекарь знает многих посетителей по имени
и всегда помогает найти нужную полку. В выходные здесь собираются дети и взрослые, чтобы читать
вместе и обсуждать истории. После встречи каждый может взять книгу домой и поделиться ею
с семьёй. Так библиотека помогает людям узнавать новое и знакомиться друг с другом.'''
words = [word.strip(string.punctuation + '«»—') for word in text.lower().split()]
words = list(filter(None, words))
long_words = list(filter(lambda word: len(word) > 4, words))
word_lengths = list(map(lambda word: (word, len(word)), long_words))
print('Слова по длине:', sorted(word_lengths, key=lambda pair: (pair[1], pair[0])))
print('Десять частых слов:', Counter(words).most_common(10))
