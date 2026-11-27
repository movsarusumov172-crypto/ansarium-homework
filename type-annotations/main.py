def calculate_total_price(price: float, quantity: int) -> float:
    return price * quantity


def concatenate_strings(first_string: str, second_string: str) -> str:
    return first_string + second_string


class Book:
    title: str
    author: str
    pages: int

    def __init__(self, title: str, author: str, pages: int) -> None:
        self.title = title
        self.author = author
        self.pages = pages


def find_max(numbers: list[int]) -> int:
    return max(numbers)


class Rectangle:
    def __init__(self, length: float, width: float) -> None:
        self.length = length
        self.width = width

    def calculate_area(self) -> float:
        return self.length * self.width

    def calculate_perimeter(self) -> float:
        return 2 * (self.length + self.width)


if __name__ == '__main__':
    print(calculate_total_price(125.5, 3))
    print(concatenate_strings('Привет, ', 'мир!'))
    book = Book('Капитанская дочка', 'А. С. Пушкин', 200)
    print(book.title, book.author, book.pages)
    print(find_max([5, 12, 3]))
    rect = Rectangle(5, 3)
    print(f'Площадь: {rect.calculate_area()}')
    print(f'Периметр: {rect.calculate_perimeter()}')
