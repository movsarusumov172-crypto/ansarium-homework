try:
    first = float(input('Первое число: '))
    second = float(input('Второе число: '))
    print('Результат:', first / second)
except ValueError:
    print('Введите корректные числа')
except ZeroDivisionError:
    print('На ноль делить нельзя')
