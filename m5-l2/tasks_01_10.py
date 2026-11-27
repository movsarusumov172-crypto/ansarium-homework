import time


def convert_to_int(text):
    try:
        result = int(text)
    except ValueError:
        return 'Ошибка: невозможно преобразовать в целое число'
    else:
        print('Преобразование успешно')
        return result
    finally:
        print('Функция convert_to_int завершена')


def safe_sum(numbers):
    try:
        total = sum(float(number) for number in numbers)
    except (TypeError, ValueError) as error:
        print('Ошибка данных:', error)
        return None
    else:
        print(f'Сумма успешно вычислена: {total}')
        return total
    finally:
        print('Завершение вычислений')


def get_from_dict(data, key):
    try:
        value = data[key]
    except KeyError:
        return f"Ключ '{key}' не найден"
    except TypeError:
        return 'Некорректный тип данных'
    else:
        print('Поиск выполнен успешно')
        return f"Значение для ключа '{key}': {value}"
    finally:
        print('Операция поиска завершена')


def safe_divide(first, second):
    try:
        result = first / second
    except ZeroDivisionError:
        return 'Ошибка: деление на ноль'
    except TypeError:
        return 'Ошибка: нечисловые аргументы'
    else:
        print(f'Результат деления: {result}')
        return result
    finally:
        print('Операция деления завершена')


def process_student_data(student):
    try:
        name = student['name']
        grade = int(student['grade'])
        attendance = float(student.get('attendance', 100))
        if not 0 <= grade <= 100:
            raise ValueError('Оценка вне диапазона')
        if grade >= 90:
            status = 'отличник'
        elif grade >= 75:
            status = 'хорошист'
        else:
            status = 'троечник'
        result = {'name': name, 'grade': grade, 'attendance': attendance, 'status': status}
    except KeyError as error:
        return f'Отсутствует поле: {error}'
    except (ValueError, TypeError) as error:
        return f'Ошибка данных: {error}'
    else:
        print('Данные успешно обработаны')
        return result
    finally:
        print('Обработка студента завершена')


def safe_string_to_number(text):
    try:
        try:
            result = int(text)
        except ValueError:
            result = float(text)
    except (ValueError, TypeError):
        return 'Ошибка: нечисловая строка'
    else:
        return result
    finally:
        print('Преобразование завершено')


def calculate_average(values):
    if not values:
        return 'Ошибка: пустой список'
    total = 0.0
    count = 0
    for value in values:
        try:
            number = float(value)
        except (ValueError, TypeError):
            print(f'Пропущено нечисловое значение: {value}')
        else:
            total += number
            count += 1
        finally:
            print('Обработка элемента завершена')
    try:
        average = total / count
    except ZeroDivisionError:
        return 'Ошибка: нет корректных числовых значений'
    return f'Среднее значение: {average:.2f}'


def deep_get(data, *keys):
    try:
        current = data
        for key in keys:
            current = current[key]
    except (KeyError, TypeError, IndexError):
        return None
    else:
        return current
    finally:
        print(f'Поиск по ключам {keys} завершен')


def process_students_grades(students_data):
    results = {}
    for name, grades in students_data.items():
        try:
            if not isinstance(grades, list):
                raise TypeError('Оценки должны быть списком')
            valid_grades = []
            for grade in grades:
                try:
                    valid_grades.append(float(grade))
                except (ValueError, TypeError):
                    print(f'Пропущена некорректная оценка: {grade}')
            if not valid_grades:
                raise ValueError('Нет корректных оценок')
            average = sum(valid_grades) / len(valid_grades)
        except TypeError:
            results[name] = 'Некорректные данные'
        except ValueError:
            results[name] = 'Нет оценок'
        else:
            results[name] = average
        finally:
            print(f'Завершена обработка студента {name}')
    return results


def validate_password(password):
    try:
        errors = []
        if len(password) < 8:
            errors.append('Не менее 8 символов')
        if not any(char.isdigit() for char in password):
            errors.append('Нужна цифра')
        if not any(char.isupper() for char in password):
            errors.append('Нужна заглавная буква')
        if not any(char.islower() for char in password):
            errors.append('Нужна строчная буква')
        if errors:
            raise ValueError('; '.join(errors))
    except (ValueError, TypeError) as error:
        print('Ошибка валидации:', error)
        return False
    else:
        return True
    finally:
        print('Валидация пароля завершена')
