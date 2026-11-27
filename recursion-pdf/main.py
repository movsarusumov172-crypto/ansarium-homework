def reverse_string(text: str) -> str:
    if not text:
        return ''
    return reverse_string(text[1:]) + text[0]


def count_vowels(text: str) -> int:
    if not text:
        return 0
    vowels = 'аеёиоуыэюя'
    return int(text[0].lower() in vowels) + count_vowels(text[1:])


def count_spaces(text: str) -> int:
    if not text:
        return 0
    return int(text[0] == ' ') + count_spaces(text[1:])


if __name__ == '__main__':
    print(reverse_string('hello'))
    print(count_vowels('Привет, мир!'))
    print(count_spaces('Привет, мир!'))
