shopping_list = ['хлеб', 'молоко', 'яйца', 'сыр']
with open('покупки.txt', 'w', encoding='utf-8') as file:
    for item in shopping_list:
        file.write(item + '\n')
print('Список покупок сохранён')
