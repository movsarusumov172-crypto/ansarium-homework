with open('numbers.txt', 'w', encoding='utf-8') as file:
    for number in range(1, 6):
        file.write(f'{number}\n')

with open('numbers.txt', encoding='utf-8') as file:
    total = sum(int(line) for line in file)
print('Сумма:', total)
