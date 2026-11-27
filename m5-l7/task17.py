import string

alphabet = string.ascii_lowercase
text = input('Текст латиницей: ').lower()
text = ''.join(filter(lambda char: char.isalnum() or char.isspace(), text))
choice = input('Шифр (1 — Цезарь, 2 — Атбаш, 3 — XOR): ')

if choice == '1':
    shift = int(input('Сдвиг: '))
    transform = lambda char: alphabet[(alphabet.index(char) + shift) % 26] if char in alphabet else char
    print('Результат:', ''.join(map(transform, text)))
elif choice == '2':
    transform = lambda char: alphabet[25 - alphabet.index(char)] if char in alphabet else char
    print('Результат:', ''.join(map(transform, text)))
elif choice == '3':
    key = int(input('Числовой ключ: '))
    if key < 0:
        print('Ключ должен быть неотрицательным')
    else:
        print('Результат (коды):', list(map(lambda char: ord(char) ^ key, text)))
else:
    print('Неизвестный шифр')
