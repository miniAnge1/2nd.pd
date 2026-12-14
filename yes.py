python

# Izveidot abas tabulas ar CREATE TABLE
import sqlite3

conn = sqlite3.connect('veikals.db')
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Kategorijas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nosaukums TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Preces (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nosaukums TEXT NOT NULL,
    cena REAL NOT NULL,
    kategorijas_id INTEGER,
    FOREIGN KEY (kategorijas_id) REFERENCES Kategorijas(id)
)
""")

# Pievienot vismaz 3 kategorijas
cursor.executemany("""
INSERT INTO Kategorijas (nosaukums)
VALUES (?)
""", [
    ('Pārtika',),
    ('Elektronika',),
    ('Apģērbi',)
])

# Pievienot vismaz 5 preces
cursor.executemany("""
INSERT INTO Preces (nosaukums, cena, kategorijas_id)
VALUES (?, ?, ?)
""", [
    ('Piens', 1.29, 1),
    ('Telefons', 399.99, 2),
    ('Krekls', 19.99, 3),
    ('Maize', 0.99, 1),
    ('Dators', 799.99, 2)
])

# Izvadīt visas preces kopā ar kategorijas nosaukumu
cursor.execute("""
SELECT Preces.nosaukums, Preces.cena,
       Kategorijas.nosaukums AS kategorija
FROM Preces
JOIN Kategorijas
ON Preces.kategorijas_id = Kategorijas.id
""")

for prece in cursor.fetchall():
    print(f"{prece[0]} | {prece[2]} | {prece[1]:.2f} EUR")

# Mainīt vienas preces cenu
cursor.execute("""
UPDATE Preces
SET cena = 2.99
WHERE id = 1
""")

# Izdzēst vienu preci
cursor.execute("""
DELETE FROM Preces
WHERE id = 1
""")

conn.commit()
conn.close()
