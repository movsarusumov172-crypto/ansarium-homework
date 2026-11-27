numbers = [1, 2, '3', 4, 'пять', 0]
for item in numbers:
    try:
        print(f'100 / {item} = {100 / float(item)}')
    except ValueError:
        print(f'{item}: не удалось преобразовать в число')
    except ZeroDivisionError:
        print(f'{item}: делить на ноль нельзя')
