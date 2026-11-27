products = [
    {'name': 'Яблоки', 'price': 120, 'quantity': 10, 'category': 'фрукты'},
    {'name': 'Бананы', 'price': 150, 'quantity': 8, 'category': 'фрукты'},
    {'name': 'Молоко', 'price': 90, 'quantity': 12, 'category': 'молочное'},
]

while True:
    print('\n1 — все, 2 — категория, 3 — по цене, 4 — самая большая стоимость, 5 — статистика')
    choice = input('Команда (0 — выход): ')
    if choice == '0':
        break
    if choice == '1':
        print(*products, sep='\n')
    elif choice == '2':
        category = input('Категория: ')
        print(*filter(lambda product: product['category'] == category, products), sep='\n')
    elif choice == '3':
        print(*sorted(products, key=lambda product: product['price']), sep='\n')
    elif choice == '4':
        cost = lambda product: product['price'] * product['quantity']
        highest = max(map(cost, products))
        print(*filter(lambda product: cost(product) == highest, products), sep='\n')
    elif choice == '5':
        for category in sorted(set(map(lambda product: product['category'], products))):
            selected = list(filter(lambda product: product['category'] == category, products))
            total = sum(map(lambda product: product['price'] * product['quantity'], selected))
            print(category, 'видов:', len(selected), 'стоимость:', total)
    else:
        print('Неизвестная команда')
