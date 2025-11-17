from typing import List, Optional
import itertools
import uuid

from classes.Schueler import Schueler


class Room:
    """
    Repräsentiert einen Schulraum bestehend aus Tischen und Stühlen.
    Default-Layout: n_tische Tische mit jeweils stuehle_pro_tisch Stühlen.

    Sitzplatz-Notation: (tisch_index, stuhl_index) beide 0-basiert.
    """

    def __init__(self, n_tische: int = 5, stuehle_pro_tisch: int = 2):
        if n_tische < 1 or stuehle_pro_tisch < 1:
            raise ValueError("Anzahl Tische und Stühle pro Tisch muss >= 1 sein")
        # tables: List of lists; each inner list holds Optional[Schueler]
        self.tables: List[List[Optional[Schueler]]] = [
            [None for _ in range(stuehle_pro_tisch)] for _ in range(n_tische)
        ]

    def kapazitaet(self) -> int:
        """Gibt die maximale Anzahl der Plätze zurück."""
        return sum(len(tisch) for tisch in self.tables)

    def freie_plaetze(self) -> List[tuple]:
        """Liste aller freien Sitzplätze als (tisch_index, stuhl_index)."""
        freie = []
        for i, tisch in enumerate(self.tables):
            for j, platz in enumerate(tisch):
                if platz is None:
                    freie.append((i, j))
        return freie

    def belege_platz(self, schueler: Schueler, tisch_index: Optional[int] = None, stuhl_index: Optional[int] = None) -> tuple:
        """
        Schreibt einen Schüler an einen bestimmten Platz oder an den ersten freien Platz.
        Gibt die belegte Position (tisch_index, stuhl_index) zurück.
        Wirft ValueError wenn kein Platz frei ist oder Index ungültig / belegt ist.
        """
        if tisch_index is None or stuhl_index is None:
            freie = self.freie_plaetze()
            if not freie:
                raise ValueError("Kein freier Platz im Raum")
            pos = freie[0]
            self.tables[pos[0]][pos[1]] = schueler
            return pos

        # feste Position
        try:
            if self.tables[tisch_index][stuhl_index] is not None:
                raise ValueError("Platz bereits belegt")
        except IndexError:
            raise ValueError("Ungültiger Tisch- oder Stuhlindex")
        self.tables[tisch_index][stuhl_index] = schueler
        return (tisch_index, stuhl_index)

    def entferne_schueler(self, schueler_id: str) -> bool:
        """Entfernt einen Schüler anhand seiner id. Gibt True zurück wenn entfernt."""
        for i, tisch in enumerate(self.tables):
            for j, platz in enumerate(tisch):
                if platz is not None and platz.id == schueler_id:
                    self.tables[i][j] = None
                    return True
        return False

    def finde_schueler(self, schueler_id: str) -> Optional[tuple]:
        """Gibt die Position (tisch_index, stuhl_index) zurück oder None wenn nicht gefunden."""
        for i, tisch in enumerate(self.tables):
            for j, platz in enumerate(tisch):
                if platz is not None and platz.id == schueler_id:
                    return (i, j)
        return None

    def liste_schueler(self) -> List[Schueler]:
        """Gibt alle eingetragenen Schüler als Liste zurück."""
        return [platz for tisch in self.tables for platz in tisch if platz is not None]

    def __str__(self) -> str:
        """Ein einfaches textuelles Sitzplan-Layout."""
        lines = []
        for i, tisch in enumerate(self.tables):
            entries = []
            for j, platz in enumerate(tisch):
                if platz is None:
                    entries.append(f"[{i}.{j}: frei]")
                else:
                    entries.append(f"[{i}.{j}: {platz.vorname} {platz.nachname}]")
            lines.append(" ".join(entries))
        return "\n".join(lines)

