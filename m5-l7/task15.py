operations = {
    '+': lambda first, second: first + second,
    '-': lambda first, second: first - second,
    '*': lambda first, second: first * second,
    '/': lambda first, second: first / second,
    '^': lambda first, second: first ** second,
    '%': lambda first, second: first % second,
}

while True:
    try:
        first = float(input('Первое число: '))
        operation = input('Операция (+, -, *, /, ^, %): ')
        if operation not in operations:
            print('Неизвестная операция')
        else:
            second = float(input('Второе число: '))
            print('Результат:', operations[operation](first, second))
    except ValueError:
        print('Введите число')
    except ZeroDivisionError:
        print('Делить на ноль нельзя')
    except OverflowError:
        print('Результат слишком велик')
    if input('Продолжить? (да/нет): ').strip().lower() != 'да':
        break
