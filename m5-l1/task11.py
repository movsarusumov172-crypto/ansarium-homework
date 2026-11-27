values = [10, '20', 0, 'тридцать', 5.5, '', '100']
converted = []
errors = []
for value in values:
    try:
        number = int(value)
    except (ValueError, TypeError) as error:
        errors.append((value, type(error).__name__))
    else:
        converted.append(number)
    finally:
        print('Обработано:', repr(value))
print('Успешные преобразования:', converted)
print('Ошибки:', errors)
print('Обработано элементов:', len(values))
