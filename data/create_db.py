import sqlite3

# SQLite-Datenbank im data-Ordner erstellen
conn = sqlite3.connect('sqlite.db')
cursor = conn.cursor()

# Beispiel-Tabelle erstellen (optional)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS beispiel (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        wert INTEGER
    )
''')

conn.commit()
conn.close()

print("Datenbank 'sqlite.db' wurde erfolgreich erstellt!")
