data = [
    {'id': 1, 'values': [4, 7, 2]},
    {'id': 2, 'values': [1, 5, 9]},
    {'id': 3, 'values': [8, 3, 6]},
    {'id': 4, 'values': [2, 2, 2]},
]
print('По сумме:', sorted(data, key=lambda item: sum(item['values'])))
print('Все значения больше 3:', list(filter(lambda item: all(x > 3 for x in item['values']), data)))
print('Максимумы:', list(map(lambda item: max(item['values']), data)))
