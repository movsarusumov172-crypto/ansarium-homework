import time


def parse_coordinates(text):
    try:
        parts = text.split(',')
        if len(parts) < 2:
            return 'Ошибка: неверный формат координат'
        if len(parts) > 2:
            return 'Ошибка: слишком много значений'
        coordinates = (float(parts[0]), float(parts[1]))
    except (ValueError, TypeError, AttributeError):
        return 'Ошибка: некорректное числовое значение'
    else:
        return coordinates
    finally:
        print('Обработка координат завершена')


def calculate_statistics(values):
    valid = []
    errors = 0
    try:
        for value in values:
            try:
                number = float(value)
            except (ValueError, TypeError):
                errors += 1
            else:
                valid.append(number)
            finally:
                print('Элемент обработан')
        if not valid:
            return 'Ошибка: нет корректных чисел'
        return {
            'sum': sum(valid),
            'average': sum(valid) / len(valid),
            'min': min(valid),
            'max': max(valid),
            'valid_count': len(valid),
            'errors': errors,
        }
    finally:
        print(f'Обработано корректно: {len(valid)}, ошибок: {errors}')


def validate_email(email):
    valid = False
    try:
        if not isinstance(email, str) or email.count('@') != 1:
            raise ValueError('Нужен один символ @')
        if any(char.isspace() for char in email):
            raise ValueError('Пробелы не допускаются')
        local, domain = email.split('@')
        if not local:
            raise ValueError('Пустая часть до @')
        if '.' not in domain:
            raise ValueError('В домене нужна точка')
        if not 2 <= len(domain.rsplit('.', 1)[1]) <= 4:
            raise ValueError('Домен должен иметь от 2 до 4 символов')
    except ValueError as error:
        print('Ошибка:', error)
        return False
    else:
        valid = True
        return True
    finally:
        print('Результат проверки:', valid)


def process_transaction(balance, amount, operation_type):
    try:
        if not isinstance(balance, (int, float)) or not isinstance(amount, (int, float)):
            raise TypeError('Некорректный тип суммы или баланса')
        if operation_type not in ('deposit', 'withdraw'):
            raise ValueError('Неверный тип операции')
        if (operation_type == 'deposit' and amount <= 0) or (
            operation_type == 'withdraw' and amount >= 0
        ):
            raise ValueError('Неверная сумма для операции')
        if balance + amount < 0:
            raise ValueError('Недостаточно средств')
        new_balance = balance + amount
    except (ValueError, TypeError) as error:
        return f'Ошибка: {error}', balance
    else:
        return new_balance
    finally:
        print(f'Операция {operation_type} завершена')


def safe_execute_operation(func, args, kwargs):
    started = time.perf_counter()
    try:
        result = func(*args, **kwargs)
    except Exception as error:
        return False, None, str(error)
    else:
        return True, result, ''
    finally:
        print(f'Время выполнения: {time.perf_counter() - started:.6f} с')
