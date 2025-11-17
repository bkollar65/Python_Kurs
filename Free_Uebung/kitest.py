import math

# Frage nach den Quadratmetern
quadratmeter = float(input("Wie viele Quadratmeter hat die Fläche? "))

# Berechne die Seitenlänge (angenommen, es ist ein Quadrat)
seitenlaenge = math.sqrt(quadratmeter)

# Gib die Seitenlänge aus
print(f"Die Seitenlänge beträgt: {seitenlaenge:.2f} Meter")