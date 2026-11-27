def sum_list(numbers):
    try:
        total = sum(numbers)
    except TypeError:
        print('Ошибка типа данных')
    else:
        print(f'Сумма: {total}')
        print('Вычисление завершено')


def divide_input():
    try:
        first = int(input('Введите первое число: '))
        second = int(input('Введите второе число: '))
        print('Результат:', first / second)
    except ZeroDivisionError:
        print('Деление на ноль невозможно!')
    except ValueError:
        print('Нужно вводить числа!')
    finally:
        print('Программа завершена')


def safe_convert_to_int(value):
    try:
        result = int(value)
    except (ValueError, TypeError):
        print(f'Ошибка преобразования: {value}')
        return None
    else:
        print('Преобразование успешно')
        return result
    finally:
        print('Функция выполнена')


def process_data(data_list):
    results = []
    for item in data_list:
        try:
            number = float(item)
            results.append(1 / number)
        except ZeroDivisionError:
            results.append('INF')
        except (ValueError, TypeError):
            results.append('ERROR')
        finally:
            print(f'Обработан элемент: {item}')
    return results


def get_user_age(users, username):
    try:
        age = users[username]
        if not isinstance(age, int):
            raise TypeError('Возраст должен быть числом')
        return f'Возраст пользователя {username}: {age}'
    except KeyError:
        return f'Пользователь {username} не найден'
    except TypeError as error:
        print('Ошибка типа:', error)
        return None
    finally:
        print('Поиск завершен')


def divide_list(numbers):
    for number in numbers:
        try:
            print(f'100 / {number} = {100 / number}')
        except ZeroDivisionError:
            print('Ошибка: деление на ноль')
        except TypeError:
            print(f'Ошибка: {number} не является числом')
        finally:
            print('-' * 20)


def input_numbers():
    total = 0.0
    count = 0
    while True:
        value = input('Введите число или стоп: ').strip()
        if value.lower() == 'стоп':
            break
        try:
            number = float(value)
        except ValueError:
            print('Введите число')
        else:
            total += number
            count += 1
    if count:
        print('Сумма:', total, 'Количество:', count, 'Среднее:', total / count)
    else:
        print('Не было введено ни одного числа')


def input_product():
    product = 1.0
    successful = 0
    for index in range(5):
        try:
            number = float(input(f'Введите число {index + 1}: '))
        except ValueError:
            print('Некорректное число')
        else:
            product *= number
            successful += 1
        finally:
            print(f'Попытка {index + 1} завершена')
    print('Успешно обработано:', successful)
    if successful:
        print('Произведение:', product)


def process_user_data(user):
    try:
        name = user['name']
        age = user.get('age')
        score = float(user['score'])
        print('Имя:', name)
        if age is None:
            print('Недостаточно данных для расчёта бонуса')
        else:
            print('Бонус:', int(age) * score)
    except KeyError as error:
        print('Отсутствует ключ:', error)
    except (ValueError, TypeError):
        print('Ошибка преобразования данных')
    finally:
        print('Обработка данных пользователя завершена')


def safe_calculator(first, second, operation):
    try:
        first_number = float(first)
        second_number = float(second)
        if operation == '+':
            return first_number + second_number
        if operation == '-':
            return first_number - second_number
        if operation == '*':
            return first_number * second_number
        if operation == '/':
            return first_number / second_number
        raise ValueError(f'Неизвестная операция: {operation}')
    except (ValueError, ZeroDivisionError) as error:
        print('Ошибка:', error)
        return None
    finally:
        print(f'Выполнена операция: {first} {operation} {second}')
