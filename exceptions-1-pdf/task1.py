numbers = [1, 2, 3, 4, 5]
try:
    print('Сумма:', sum(numbers))
except TypeError:
    print('В списке есть нечисловое значение')
