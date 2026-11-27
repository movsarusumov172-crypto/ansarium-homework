products = [('Яблоки', 100, 5), ('Бананы', 'пятьдесят', 3),
            ('', 80, -2), ('Апельсины', 120, 'четыре')]
total = 0.0
for name, price, quantity in products:
    try:
        if not name:
            raise ValueError('отсутствует название продукта')
        try:
            price_number = float(price)
        except (ValueError, TypeError) as error:
            raise ValueError(f'цена {price!r} не является числом') from error
        try:
            quantity_number = float(quantity)
        except (ValueError, TypeError) as error:
            raise ValueError(f'количество {quantity!r} не является числом') from error
        if price_number < 0 or quantity_number < 0:
            raise ValueError('цена и количество не могут быть отрицательными')
        cost = price_number * quantity_number
    except ValueError as error:
        print(f'{name or "[пустое название]"}: ошибка — {error}')
    else:
        total += cost
        print(f'{name}: {price_number:g} × {quantity_number:g} = {cost:g}')
    finally:
        print('Обработка продукта завершена')
print('Общая стоимость корректных продуктов:', total)
