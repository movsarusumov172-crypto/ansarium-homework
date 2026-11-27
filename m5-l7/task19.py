from math import pi

figures = [
    {'type': 'круг', 'radius': 3},
    {'type': 'прямоугольник', 'width': 4, 'height': 5},
    {'type': 'квадрат', 'side': 6},
]
areas = {
    'круг': lambda figure: pi * figure['radius'] ** 2,
    'прямоугольник': lambda figure: figure['width'] * figure['height'],
    'квадрат': lambda figure: figure['side'] ** 2,
}
perimeters = {
    'круг': lambda figure: 2 * pi * figure['radius'],
    'прямоугольник': lambda figure: 2 * (figure['width'] + figure['height']),
    'квадрат': lambda figure: 4 * figure['side'],
}
area = lambda figure: areas[figure['type']](figure)
perimeter = lambda figure: perimeters[figure['type']](figure)
for figure in figures:
    print(figure['type'], 'площадь:', round(area(figure), 2),
          'периметр:', round(perimeter(figure), 2))
print('Площадь больше 25:', list(filter(lambda figure: area(figure) > 25, figures)))
print('По площади:', sorted(figures, key=lambda figure: area(figure)))
print('По периметру:', sorted(figures, key=lambda figure: perimeter(figure)))
