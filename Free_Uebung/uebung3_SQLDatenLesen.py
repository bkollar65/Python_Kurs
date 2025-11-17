import sqlite3

# Verbindung zur SQLite-Datenbank herstellen
conn = sqlite3.connect('data/sqlite.db')
cursor = conn.cursor()

# Alle Tabellen in der Datenbank anzeigen
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Verfügbare Tabellen:")
for table in tables:
    print(f"  - {table[0]}")

# Daten aus der ersten Tabelle lesen (falls vorhanden)
if tables:
    table_name = tables[0][0]
    print(f"\nDaten aus Tabelle '{table_name}':")
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    
    # Spaltennamen anzeigen
    column_names = [description[0] for description in cursor.description]
    print(f"Spalten: {', '.join(column_names)}")
    
    # Daten anzeigen
    for row in rows:
        print(row)

# Verbindung schließen
conn.close()