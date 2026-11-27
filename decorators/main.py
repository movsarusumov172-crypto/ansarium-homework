from functools import wraps


def double_result(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs) * 2

    return wrapper


def greet_decorator(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print('Здравствуйте!')
        return function(*args, **kwargs)

    return wrapper


class RequireAuth:
    def __init__(self, required_role):
        self.required_role = required_role

    def __call__(self, function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            if kwargs.get('user_role') != self.required_role:
                raise PermissionError('Недостаточно прав')
            return function(*args, **kwargs)

        return wrapper


def cache(function):
    results = {}

    @wraps(function)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in results:
            results[key] = function(*args, **kwargs)
        return results[key]

    return wrapper


@double_result
def add(first, second):
    return first + second


@greet_decorator
def introduce(name):
    print(f'Меня зовут {name}')


@RequireAuth('admin')
def show_report(*, user_role):
    return 'Отчёт открыт'


@cache
def square(number):
    print('Вычисляю квадрат')
    return number * number


if __name__ == '__main__':
    print(add(2, 3))
    introduce('Амина')
    print(show_report(user_role='admin'))
    print(square(5))
    print(square(5))
