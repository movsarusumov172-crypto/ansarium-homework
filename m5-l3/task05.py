def count_lines(filename: str) -> int | str:
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return len(file.readlines())
    except FileNotFoundError:
        return 'Файл не найден'


if __name__ == '__main__':
    print(count_lines('покупки.txt'))
