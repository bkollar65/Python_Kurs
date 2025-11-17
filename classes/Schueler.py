# Schuele.py

import uuid


class Schueler:
    """Repräsentiert einen Schüler / eine Schülerin mit Namen und Adresse."""

    def __init__(self, vorname: str, nachname: str, adresse: str):
        self.id = str(uuid.uuid4())
        self.vorname = vorname
        self.nachname = nachname
        self.adresse = adresse

    def __repr__(self) -> str:
        return f"Schueler({self.vorname} {self.nachname})"

    def fullname(self) -> str:
        return f"{self.vorname} {self.nachname}"
