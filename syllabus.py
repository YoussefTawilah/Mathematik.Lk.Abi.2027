"""Navigation in der Reihenfolge der Themenstruktur."""

from pathlib import Path

OUTLINE = {}
LABELS = {}
for line in (
    Path(__file__).with_name("themen.txt").read_text(encoding="utf-8").splitlines()
):
    number, title = line.split(" ", 1)
    LABELS[number] = line
    parts = number.split(".")
    if len(parts) == 1:
        OUTLINE[number] = {}
    elif len(parts) == 2:
        OUTLINE[parts[0]][number] = []
    else:
        OUTLINE[parts[0]][".".join(parts[:2])].append(number)

# Spezialisierte Aufgaben verwenden ihre Themen-ID direkt. Bestehende
# Generatoren mit passendem Arbeitsauftrag werden über ihren Namen eingebunden.
ROWS = {
    "1.1": "||Grenzwert an einer Stelle|||Grenzwert im Unendlichen||Lineare Näherung",
    "1.2": "Mittlere Änderungsrate|||Momentane Änderungsrate|Mittlere Änderungsrate|Momentane Änderungsrate|",
    "1.3": "||||||||Logarithmus ableiten|Produkt- und Kettenregel",
    "1.4": "Monotonie und Extrempunkte|Krümmung und Wendepunkt|||||Tangente|Normale||||Newtonverfahren",
    "1.5": "Funktion aus Bedingungen|Funktionsschar und Ortskurve|Funktionsschar und Ortskurve|Extremwert im Sachzusammenhang|Extremwert im Sachzusammenhang",
    "1.6": "Stammfunktion nachweisen|||Lineare Substitution|Logarithmische Stammfunktion|||||Bestimmtes Integral|Integralfunktion und Hauptsatz||Fläche zwischen Graphen||Rotationsvolumen|",
    "2.1": "|Geraden darstellen|Ebenen darstellen|||Ebenen darstellen|Gerade zeichnen",
    "2.2": "Gerade und Gerade|Gerade und Ebene|Ebene und Ebene|||Winkel Gerade–Gerade|Winkel Gerade–Ebene|Winkel Ebene–Ebene",
    "2.3": "Hesse-Normalenform|Abstand Punkt–Ebene|Abstand Punkt–Gerade|Abstand Gerade–Gerade|",
    "2.4": "Kreisgleichung aufstellen|Kreisgleichungen|Punkt und Kreis|Gerade und Kreis|Kreis und Kreis|Gerade und Kreis|Tangente im Berührpunkt|Tangenten durch äußeren Punkt",
    "2.5": "",
    "3.1": "|||Vierfeldertafel|Bedingte Wahrscheinlichkeit berechnen|Unabhängigkeit prüfen",
    "3.2": "Diskrete und stetige Zufallsgrößen||Erwartungswert und Streuung",
    "3.3": "Bernoulli-Kette und Parameter||Einzelwahrscheinlichkeit|Bernoulli-Kette und Parameter||Kumulierte Wahrscheinlichkeit|Binomialverteilung skizzieren|Binomialverteilung am Graphen|Erwartungswert und Streuung||",
    "3.4": "||Intervallwahrscheinlichkeit|",
    "3.5": "|Repräsentative Stichprobe|Stichproben simulieren|Prognoseintervall|Punktschätzung||Prognoseintervall|Konfidenzintervall|",
}
TARGET = {
    number: name or number
    for units in OUTLINE.values()
    for unit, topics in units.items()
    for number, name in zip(topics, ROWS[unit].split("|"), strict=True)
}


def read_explanations():
    sections = Path(__file__).with_name("lernwissen.md").read_text(encoding="utf-8")
    result = {}
    for section in sections.split("### ")[1:]:
        number, body = section.split("\n", 1)
        if number in result or not body.strip():
            raise ValueError(f"Fehlerhafte Themenerklärung für {number}")
        result[number] = body.strip()
    return result


EXPLANATIONS = read_explanations()


def read_bundles():
    result = {}
    source = Path(__file__).with_name("themen_buendel.md").read_text(encoding="utf-8")
    for section in source.split("### ")[1:]:
        heading, goals, content = section.split("\n", 2)
        key = heading.split(" ", 1)[0]
        result[key] = (heading, goals.split(), content.strip())
    return result


BUNDLES = read_bundles()
