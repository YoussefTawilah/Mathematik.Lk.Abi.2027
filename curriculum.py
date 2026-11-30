"""Lehrplanfolge. Eigene Kurzfassungen der Kompetenzstichpunkte, FLP 2022, S. 55/68."""

from catalog import ACTIVE

# Abschnitt -> Kompetenzstichpunkt -> einzeln anwählbare Übung.
PLAN = {
    "Grundlagen aus Klasse 10": {
        "Objekten in Ebene und Raum Koordinaten zuordnen": ["Koordinatensystem wählen"],
        "Punktkoordinaten an einem Körper ermitteln": ["Punkte und Körper im Raum"],
        "Einfache Figuren im Koordinatensystem darstellen": ["Figur zeichnen"],
        "Verschiebungen ausführen und als Vektoren beschreiben": [
            "Vektoren und Verschiebungen"
        ],
        "Vektoren als Pfeilklassen erkennen": ["Gleiche Pfeile erkennen"],
        "Vektorbeträge bestimmen": ["Vektorrechnung und Längen"],
        "Mit Vektoren rechnen und Rechenregeln begründen": [
            "Linearkombination berechnen",
            "Rechenregel begründen",
        ],
        "Lineare Abhängigkeit und Unabhängigkeit prüfen": ["Lineare Abhängigkeit"],
        "Lösbarkeitsfälle linearer Gleichungssysteme beurteilen": [
            "Lösungsmenge eines LGS"
        ],
        "LGS mit drei Variablen lösen und den Weg erläutern": [
            "Lineare Gleichungssysteme"
        ],
        "Skalarprodukte berechnen und geometrisch deuten": ["Skalarprodukt"],
        "Orthogonalität prüfen und Winkel zwischen Vektoren bestimmen": [
            "Orthogonalität prüfen",
            "Winkel zwischen Vektoren",
        ],
        "Normalenvektoren mit dem Vektorprodukt bestimmen": ["Vektorprodukt"],
        "Geometrische und außermathematische Anwendungen lösen": [
            "Geometrische Vektoraufgabe",
            "Bewegung im Raum",
        ],
    },
    "Geraden und Ebenen": {
        "Geraden und Ebenen ins Koordinatensystem zeichnen": [
            "Gerade zeichnen",
            "Ebene zeichnen",
        ],
        "Geraden und Ebenen mit Gleichungen beschreiben": [
            "Geraden darstellen",
            "Ebenen darstellen",
            "Hesse-Normalenform",
        ],
        "Lage untersuchen, Schnittmengen bestimmen und Winkel berechnen": [
            "Gerade und Gerade",
            "Winkel Gerade–Gerade",
            "Gerade und Ebene",
            "Winkel Gerade–Ebene",
            "Ebene und Ebene",
            "Winkel Ebene–Ebene",
        ],
        "Abstände berechnen": [ACTIVE, "Abstand Punkt–Gerade", "Abstand Gerade–Gerade"],
        "Geometrische und außermathematische Anwendungen lösen": [
            "Geometrische Schnittfigur",
            "Figuren, Körper und Modelle",
        ],
    },
    "Kreise in der Ebene": {
        "Kreisgleichungen bestimmen und ihre Parameter ablesen": [
            "Kreisgleichung aufstellen",
            "Kreisgleichungen",
        ],
        "Lage und Schnittmengen untersuchen": [
            "Punkt und Kreis",
            "Gerade und Kreis",
            "Kreis und Kreis",
        ],
        "Kreistangenten durch Gleichungen beschreiben": [
            "Tangente im Berührpunkt",
            "Tangenten durch äußeren Punkt",
        ],
        "Geometrische und außermathematische Anwendungen lösen": [
            "Sehnenlänge bestimmen",
            "Anwendungen mit Kreisen",
        ],
    },
}

BASE = {
    "Koordinatensystem wählen": "Punkte und Körper im Raum",
    "Figur zeichnen": "Punkte und Körper im Raum",
    "Gleiche Pfeile erkennen": "Vektoren und Verschiebungen",
    "Linearkombination berechnen": "Vektorrechnung und Längen",
    "Rechenregel begründen": "Vektorrechnung und Längen",
    "Lösungsmenge eines LGS": "Lineare Gleichungssysteme",
    "Orthogonalität prüfen": "Skalarprodukt",
    "Winkel zwischen Vektoren": "Skalarprodukt",
    "Geometrische Vektoraufgabe": "Vektorrechnung und Längen",
    "Bewegung im Raum": "Vektoren und Verschiebungen",
    "Gerade zeichnen": "Geraden darstellen",
    "Ebene zeichnen": "Ebenen darstellen",
    **{
        label: "Schnittwinkel"
        for label in (
            "Winkel Gerade–Gerade",
            "Winkel Gerade–Ebene",
            "Winkel Ebene–Ebene",
        )
    },
    "Geometrische Schnittfigur": "Figuren, Körper und Modelle",
    "Kreisgleichung aufstellen": "Kreisgleichungen",
    "Tangente im Berührpunkt": "Kreistangenten",
    "Tangenten durch äußeren Punkt": "Kreistangenten",
    "Sehnenlänge bestimmen": "Gerade und Kreis",
}


def location(topic):
    for group, units in PLAN.items():
        for unit, leaves in units.items():
            if topic in leaves:
                return group, unit
    # Alte gespeicherte Sammelaufgaben behalten ihre ursprüngliche Variante.
    return location(
        {
            "Kreistangenten": "Tangente im Berührpunkt",
            "Schnittwinkel": "Winkel Gerade–Gerade",
        }[topic]
    )
