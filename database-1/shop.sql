CREATE TABLE items (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price INTEGER NOT NULL,
    amount INTEGER NOT NULL
);

INSERT INTO items (name, category, price, amount) VALUES
    ('ARDOR GAMING', 'игровая', 4099, 5),
    ('A4Tech Bloody', 'игровая', 2399, 8),
    ('Redragon Apas', 'игровая', 6499, 12),
    ('Logitech G413', 'игровая', 6999, 6),
    ('Ritmix', 'офисная', 650, 20),
    ('ExeGate', 'офисная', 1500, 10),
    ('Aceline', 'офисная', 850, 15);

SELECT id, name, category, price, amount
FROM items
WHERE category = 'игровая' AND price > 5000;

SELECT id, name, category, price, amount
FROM items
WHERE category = 'игровая' AND price > 2000 AND amount > 3;

SELECT id, name, category, price, amount
FROM items
WHERE category = 'офисная' AND price < 1000;

SELECT id, name, category, price, amount
FROM items
WHERE category = 'офисная' AND name = 'ExeGate';
