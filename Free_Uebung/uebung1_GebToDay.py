from datetime import date, datetime
import sys, os

# uebung1.py
# Fragt nach dem Geburtsdatum und gibt die Anzahl Tage bis heute aus.

20
def parse_date(s: str):
    formats = ["%d.%m.%Y", "%d/%m/%Y", "%Y-%m-%d", "%d %m %Y", "%d-%m-%Y"]
    for fmt in formats:
        try:
            return datetime.strptime(s.strip(), fmt).date()
        except ValueError:
            continue
    raise ValueError("Kein bekanntes Datumsformat.")

def main():
    # Clean Terminal Container Output

    while True:
        s = input("Bitte gib dein Geburtsdatum ein (z.B. DD.MM.YYYY oder YYYY-MM-DD): ")
        try:
            geb = parse_date(s)
        except ValueError:
            print("Ungültiges Format. Versuche z.B. 31.12.1990 oder 1990-12-31.")
            continue

        heute = date.today()
        if geb > heute:
            print("Das Geburtsdatum liegt in der Zukunft. Bitte erneut eingeben.")
            continue

        tage = (heute - geb).days
        print(f"Seit deinem Geburtsdatum sind {tage} Tage vergangen.")
        break

if __name__ == "__main__":
    main()