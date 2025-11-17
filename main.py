import sys
import logging
import argparse
from typing import List

from classes import Room, Schueler

# main.py
class Main:
    VERSION = "0.1.0"

    def __init__(self, argv: List[str] | None = None) -> None:
        self.argv = argv if argv is not None else sys.argv[1:]
        self.logger = logging.getLogger("Main")
        self.args = self._parse_args(self.argv)
        self._configure_logging()

    def _configure_logging(self) -> None:
        level = logging.DEBUG if self.args.verbose else logging.INFO
        formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
        
        # Stream-Handler für Konsole
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)
        
        # File-Handler für Log-Datei
        file_handler = logging.FileHandler("log/main.log", encoding="utf-8")
        file_handler.setFormatter(formatter)
        
        if not self.logger.handlers:
            self.logger.addHandler(stream_handler)
            self.logger.addHandler(file_handler)
        self.logger.setLevel(level)

    def _parse_args(self, argv: List[str]) -> argparse.Namespace:
        parser = argparse.ArgumentParser(prog="main", description="Beispiel Main-Klasse")
        parser.add_argument("-v", "--verbose", action="store_true", help="Ausführliche Ausgabe aktivieren")
        parser.add_argument("--version", action="store_true", help="Version anzeigen und beenden")
        return parser.parse_args(argv)

    def run(self) -> int:
        """Hauptlogik der Anwendung. Gibt einen Exit-Code zurück."""
        if self.args.version:
            print(self.VERSION)
            return 0

        self.logger.info("Anwendung startet")
        try:
            # TODO: Anwendungscode hier einfügen
            self.logger.debug("Argumente: %s", self.argv)
            # Beispielaktion
            result = self._do_work()
            self.logger.info("Fertig mit Ergebnis: %s", result)
            return 0
        except Exception as e:
            self.logger.exception("Fehler während der Ausführung: %s", e)
            return 1

    def _do_work(self) -> str:
        """Platzhalter-Methode für die eigentliche Arbeit."""
        # Implementiere hier die konkrete Logik
        return "ok"


def main() -> None:
    # Kurzes Beispiel
    raum = Room(n_tische=3, stuehle_pro_tisch=2)
    s1 = Schueler("Anna", "Müller", "Musterstraße 1")
    s2 = Schueler("Max", "Meier", "Beispielweg 2")

    raum.belege_platz(s1)               # erster freier Platz
    raum.belege_platz(s2, 1, 0)         # Tisch 1, Stuhl 0
    print(raum)
    print("Freie Plätze:", raum.freie_plaetze())
    print("Alle Schüler:", raum.liste_schueler())
    
    # Starte Main-Anwendung
    app = Main()
    sys.exit(app.run())


if __name__ == "__main__":
    main()