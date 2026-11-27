def add_mood_record(date: str, mood: str, description: str) -> None:
    with open('дневник_настроения.txt', 'a', encoding='utf-8') as file:
        file.write(f'{date} | {mood} | {description}\n')
    print('Запись добавлена')


if __name__ == '__main__':
    add_mood_record('01.01.2024', 'радостное', 'Хорошо отдохнул')
