products = [
    {'name': 'Apple', 'price': 1.5, 'quantity': 10},
    {'name': 'Banana', 'price': 0.8, 'quantity': 15},
    {'name': 'Orange', 'price': 2.0, 'quantity': 8},
    {'name': 'Mango', 'price': 3.5, 'quantity': 5},
    {'name': 'Grapes', 'price': 2.8, 'quantity': 12},
]
print('Стоимость:', list(map(lambda item: item['price'] * item['quantity'], products)))
print('Дороже 20:', list(filter(lambda item: item['price'] * item['quantity'] > 20, products)))
print('По количеству:', sorted(products, key=lambda item: item['quantity'], reverse=True))
