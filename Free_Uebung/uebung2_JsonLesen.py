import json
import os

def load_json_data(filepath):
    """Lädt JSON-Daten aus einer Datei."""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Fehler: Die Datei '{filepath}' wurde nicht gefunden.")
        return None
    except json.JSONDecodeError:
        print(f"Fehler: Die Datei '{filepath}' enthält ungültiges JSON.")
        return None


def search_data(data, query):
    """Durchsucht die Daten nach dem Query-String."""
    results = []
    query_lower = query.lower()
    
    if isinstance(data, dict):
        for key, value in data.items():
            if query_lower in str(key).lower() or query_lower in str(value).lower():
                results.append({key: value})
            if isinstance(value, (dict, list)):
                results.extend(search_data(value, query))
    elif isinstance(data, list):
        for item in data:
            if isinstance(item, (dict, list)):
                results.extend(search_data(item, query))
            elif query_lower in str(item).lower():
                results.append(item)
    
    return results


def main():
    filepath = 'data/data.json'
    
    # Daten laden
    data = load_json_data(filepath)
    
    if data is None:
        return
    
    # Alle Daten ausgeben
    print("=== Gesamte Daten ===")
    print(json.dumps(data, indent=2, ensure_ascii=False))
    print("\n")
    
    # Query-Schleife
    while True:
        query = input("Geben Sie einen Suchbegriff ein (oder 'exit' zum Beenden): ").strip()
        
        if query.lower() == 'exit':
            print("Programm beendet.")
            break
        
        if not query:
            print("Bitte geben Sie einen gültigen Suchbegriff ein.\n")
            continue
        
        results = search_data(data, query)
        
        if results:
            print(f"\n=== Suchergebnisse für '{query}' ===")
            print(json.dumps(results, indent=2, ensure_ascii=False))
        else:
            print(f"\nKeine Ergebnisse für '{query}' gefunden.")
        
        print("\n")


if __name__ == "__main__":
    main()