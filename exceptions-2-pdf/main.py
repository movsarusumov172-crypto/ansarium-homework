def convert_to_integer(text: str) -> int | None:
    try:
        number = int(text)
    except ValueError:
        print('Не удалось преобразовать строку в целое число')
        return None
    else:
        return number
    finally:
        print('Преобразование завершено')


def sum_numbers(numbers: list[float]) -> float | None:
    try:
        total = sum(numbers)
    except TypeError:
        print('Список должен содержать числа')
        return None
    else:
        return total
    finally:
        print('Подсчёт завершён')


def get_value(data: dict, key: str) -> object:
    try:
        value = data[key]
    except KeyError:
        print('Ключ не найден')
        return None
    else:
        return value
    finally:
        print('Поиск завершён')


def format_time(time_str: str) -> str:
    try:
        parts = time_str.split(':')
        if len(parts) != 2 or any(len(part) != 2 or not part.isdigit() for part in parts):
            raise ValueError('Ожидается формат ЧЧ:ММ')
        hours, minutes = int(parts[0]), int(parts[1])
        if not 0 <= hours <= 23 or not 0 <= minutes <= 59:
            raise ValueError('Время вне диапазона')
    except (ValueError, IndexError):
        return 'Ошибка: некорректный формат времени.'
    return f'Время: {hours} часов, {minutes} минут.'


def sum_positive_numbers(numbers: list[str]) -> str:
    total = 0.0
    found = False
    for text in numbers:
        try:
            number = float(text)
        except ValueError:
            continue
        if number > 0:
            total += number
            found = True
    if not found:
        return 'Нет положительных чисел.'
    return f'Сумма положительных чисел: {total:.2f}'


def get_element_by_index(items: list[str], index: int) -> str:
    try:
        return items[index]
    except IndexError:
        return 'Ошибка: индекс вне диапазона.'
    except TypeError:
        return 'Ошибка: индекс должен быть целым числом.'


if __name__ == '__main__':
    print(convert_to_integer('42'))
    print(sum_numbers([1, 2, 3]))
    print(get_value({'name': 'Амина'}, 'name'))
    print(format_time('14:30'))
    print(sum_positive_numbers(['1.5', '2', '-3', 'ошибка']))
    print(get_element_by_index(['один', 'два'], 1))
