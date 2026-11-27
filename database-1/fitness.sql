CREATE TABLE clients (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    membership_type TEXT NOT NULL
        CHECK (membership_type IN ('месячный', 'годовой', 'разовый')),
    join_date TEXT NOT NULL,
    trainer_assigned TEXT
);

INSERT INTO clients (name, age, membership_type, join_date, trainer_assigned) VALUES
    ('Алина', 25, 'годовой', '2024-02-15', 'Марина'),
    ('Руслан', 34, 'месячный', '2023-12-10', NULL),
    ('Амина', 31, 'разовый', '2024-01-01', 'Ибрагим'),
    ('Тимур', 40, 'годовой', '2025-03-12', NULL),
    ('Лейла', 22, 'месячный', '2024-07-01', 'Марина');

SELECT id, name, age, membership_type, join_date, trainer_assigned
FROM clients
WHERE membership_type = 'годовой';

SELECT id, name, age, membership_type, join_date, trainer_assigned
FROM clients
WHERE age > 30;

SELECT id, name, age, membership_type, join_date, trainer_assigned
FROM clients
WHERE trainer_assigned IS NULL;

SELECT id, name, age, membership_type, join_date, trainer_assigned
FROM clients
WHERE join_date > '2024-01-01';
