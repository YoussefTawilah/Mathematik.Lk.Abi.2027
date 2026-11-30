"""Übungen zu einzelnen Tätigkeiten innerhalb der Lehrplanstichpunkte."""

import sympy as s
from basics import Exercise, V, pt, exercise
from circles import circles, ring, IDEAS as CIRCLES
from space import parameters, spatial, line, plane, straight, IDEAS as SPACE
from geometry import AID, FREE
from curriculum import BASE
from extensions import additional

ANGLE = ["Winkel Gerade–Gerade", "Winkel Gerade–Ebene", "Winkel Ebene–Ebene"]


def make(topic, mode, seed):
    if topic == "Gerade und Ebene" and seed >= 1 << 48 and seed % 4 in (1, 3):
        return plane_family(mode, seed)
    if topic in ANGLE:
        return spatial("Schnittwinkel", mode, seed, angle_case=ANGLE.index(topic))
    if topic in ("Tangente im Berührpunkt", "Tangenten durch äußeren Punkt"):
        return circles(
            "Kreistangenten", mode, seed, external=topic.startswith("Tangenten")
        )
    if topic == "Lösungsmenge eines LGS":
        return (exercise if seed % 3 == 0 else additional)(
            "Lineare Gleichungssysteme", mode, seed
        )
    if topic in BASE:
        return focused(topic, mode, seed)
    if topic in SPACE:
        return spatial(topic, mode, seed)
    if topic in CIRCLES:
        return circles(topic, mode, seed)
    return exercise(topic, mode, seed)


def focused(topic, mode, seed):
    rng, a, u, v, n = parameters(mode, seed)
    k = rng.randint(2, 4 if mode == FREE else 8)
    b, c = a + k * u, a + v
    parts = []

    def part(prompt, marks, *steps):
        parts.append((prompt, marks, list(steps)))

    traces = [("A", [a], False), ("B", [b], False), ("C", [c], False)]
    given = f"A{pt(a)}, B{pt(b)}, C{pt(c)}."
    if topic == "Koordinatensystem wählen":
        north, up = rng.randint(1, 12), rng.randint(1, 8)
        given = f"Von einer Hallenecke O aus liegt P um {k} m nach Osten, {north} m nach Norden und {up} m höher."
        p = V([k, north, up])
        part(
            "Wählen Sie ein Koordinatensystem, geben Sie die Koordinaten von P an und erklären Sie Ihre Wahl.",
            3,
            "Lege den Ursprung nach O. Wähle Osten als positive x-, Norden als positive y- und oben als positive z-Richtung. Eine Einheit entspricht einem Meter (2 BE).",
            f"So hat P die Koordinaten {pt(p)}. Andere konsistent erklärte Systeme sind möglich (1 BE).",
        )
        traces = [("O", [0 * a], False), ("P", [p], True)]
    elif topic in ("Figur zeichnen", "Gerade zeichnen", "Ebene zeichnen"):
        if topic == "Gerade zeichnen":
            given = f"g: {straight(a, u)}."
            part(
                "Stellen Sie g im räumlichen Koordinatensystem dar und erläutern Sie Ihre Konstruktion.",
                3,
                f"Für t = 0 erhältst du den Stützpunkt {pt(a)} (1 BE). Für t = 1 erhältst du {pt(a + u)} (1 BE). Markiere beide und verlängere ihre Verbindung in beide Richtungen (1 BE).",
            )
            traces = [("Stützpunkt", [a], False), line("Gerade", a, u, True)]
        elif topic == "Ebene zeichnen":
            given = f"E: X = {pt(a)} + r·{pt(u)} + t·{pt(v)}."
            part(
                "Zeichnen Sie einen Ausschnitt von E. Begründen Sie die Lage seiner vier Ecken.",
                4,
                f"Für (r,t) = (0,0), (1,0), (0,1) erhältst du {pt(a)}, {pt(a + u)}, {pt(a + v)} (2 BE).",
                f"Beide Richtungen zusammen liefern {pt(a + u + v)} (1 BE). Verbinde diese Punkte zu einem Parallelogramm (1 BE).",
            )
            traces = [
                ("Stützpunkt", [a], False),
                ("Ebene (Ausschnitt)", [a, a + u, a + u + v, a + v, a], True),
            ]
        else:
            part(
                "Tragen Sie A, B, C ein und ergänzen Sie das Parallelogramm ABCD.",
                4,
                f"Markiere die drei gegebenen Punkte (1 BE). Von A nach D brauchst du denselben Vektor wie von B nach C: {pt(c - b)} (1 BE).",
                f"D = A + C − B = {pt(a + c - b)} (1 BE). Schließe den Umriss in der Reihenfolge ABCDA (1 BE).",
            )
            traces.append(("Parallelogramm", [a, b, c, a + c - b, a], True))
    elif topic in (
        "Gleiche Pfeile erkennen",
        "Rechenregel begründen",
        "Linearkombination berechnen",
        "Geometrische Vektoraufgabe",
        "Bewegung im Raum",
    ):
        if topic == "Gleiche Pfeile erkennen":
            end = c + (b - a) * (1 if rng.randrange(2) else -1)
            given += f" D{pt(end)}."
            part(
                "Entscheiden Sie, ob die gerichteten Pfeile AB und CD denselben Vektor darstellen. Begründen Sie.",
                3,
                f"AB = {pt(b - a)}, CD = {pt(end - c)} (2 BE). "
                + (
                    "Die Differenzen stimmen überein, also dieselbe Pfeilklasse."
                    if end - c == b - a
                    else "Die Pfeile sind entgegengesetzt gerichtet, also verschiedene Pfeilklassen."
                )
                + " (1 BE).",
            )
            traces = [("AB", [a, b], False), ("CD", [c, end], False)]
        elif topic == "Rechenregel begründen":
            w = u + v
            given = f"u = {pt(u)}, v = {pt(v)}, k = {k}."
            part(
                "Überprüfen Sie k(u+v) = ku+kv am Beispiel und begründen Sie die allgemeine Regel.",
                4,
                f"Links ergibt sich {k} · {pt(w)} = {pt(k * w)} (1 BE). Rechts ergibt sich {pt(k * u)} + {pt(k * v)} = {pt(k * w)} (1 BE).",
                "In jeder Komponente gilt das Distributivgesetz für reelle Zahlen. Deshalb stimmen alle Komponenten auch bei beliebigen Vektoren überein (2 BE).",
            )
            traces = [
                ("ku", [0 * a, k * u], False),
                ("Summe", [0 * a, k * u, k * w], True),
            ]
        elif topic == "Geometrische Vektoraufgabe":
            part(
                "Bestimmen Sie den Mittelpunkt von AB und die Länge der Seitenhalbierenden von C.",
                4,
                f"M = (A+B)/2 = {pt((a + b) / 2)} (2 BE). CM = {pt((a + b) / 2 - c)} (1 BE). Der Betrag ist {((a + b) / 2 - c).norm()} LE (1 BE).",
            )
            traces += [
                ("Dreieck", [a, b, c, a], False),
                ("Seitenhalbierende", [c, (a + b) / 2], True),
            ]
        else:
            w = k * u + v
            move = topic == "Bewegung im Raum"
            given = (
                f"Ein Roboter startet in A{pt(a)}. Er fährt {k} Sekunden mit der Geschwindigkeit {pt(u)} m/s und anschließend eine Sekunde mit {pt(v)} m/s."
                if move
                else f"u = {pt(u)}, v = {pt(v)}."
            )
            part(
                "Berechnen Sie Verschiebung und Endpunkt."
                if move
                else f"Berechnen und zeichnen Sie {k}u + v.",
                3,
                f"Der erste Teilvektor ist {pt(k * u)} (1 BE). Addition von v ergibt {pt(w)} (1 BE).",
                (
                    f"Addition zum Startpunkt liefert {pt(a + w)}."
                    if move
                    else "Zeichne v an die Spitze des ersten Pfeils. Der Summenpfeil führt vom Ursprung zum Endpunkt."
                )
                + " (1 BE).",
            )
            origin = a if move else 0 * a
            traces = [
                ("Start", [origin], False),
                ("Weg", [origin, origin + k * u, origin + w], True),
            ]
    elif topic in ("Orthogonalität prüfen", "Winkel zwischen Vektoren"):
        w = v if rng.randrange(3) == 0 else v + k * u
        given = f"u = {pt(u)}, w = {pt(w)}."
        dot = u.dot(w)
        cosine = dot / (u.norm() * w.norm())
        if topic == "Orthogonalität prüfen":
            part(
                "Untersuchen Sie die Vektoren auf Orthogonalität.",
                2,
                f"u · w = {dot} (1 BE). "
                + (
                    "Das Skalarprodukt verschwindet. Die Vektoren stehen senkrecht."
                    if dot == 0
                    else "Das Skalarprodukt ist ungleich null. Die Vektoren stehen nicht senkrecht."
                )
                + " (1 BE).",
            )
        else:
            part(
                "Bestimmen Sie den Winkel zwischen u und w. Geben Sie einen exakten Ausdruck an.",
                3,
                f"u · w = {dot} (1 BE). Die Normierung durch |u|·|w| liefert cos(α) = {cosine} (1 BE).",
                f"Also α = arccos({cosine}), ungefähr {float(s.deg(s.acos(cosine))):.1f}° (1 BE).",
            )
        traces = [("u", [0 * a, u], False), ("w", [0 * a, w], False)]
    elif topic == "Geometrische Schnittfigur":
        top = a + k * n
        r = s.Rational(rng.randint(1, k - 1), k)
        points = [top + r * (p - top) for p in (a, b, c)]
        given += f" S{pt(top)} ist die Spitze des Tetraeders. Q{pt(points[0])} liegt auf SA. Durch Q verläuft eine zu ABC parallele Ebene."
        part(
            "Ermitteln Sie die übrigen Ecken der Schnittfigur und begründen Sie Ihren Ansatz.",
            4,
            f"Q = S + r(A−S) ergibt r = {r} (1 BE). Wegen der Parallelität gilt dieser Streckfaktor auf allen Kanten von S aus (1 BE).",
            f"S + r(B−S) = {pt(points[1])}, S + r(C−S) = {pt(points[2])} (2 BE).",
        )
        traces = [
            ("Grundfläche", [a, b, c, a], False),
            ("Seitenkanten", [a, top, b, top, c], False),
            ("Q", [points[0]], False),
            ("Schnitt", points + [points[0]], True),
        ]
    elif topic in ("Kreisgleichung aufstellen", "Sehnenlänge bestimmen"):
        m = V(a[:2])
        radius = s.Integer(k + 1)
        p = m + V([k, 1])
        x = V(s.symbols("x y"))
        if topic == "Kreisgleichung aufstellen":
            given = f"M{pt(m)} ist Mittelpunkt eines Kreises durch P{pt(p)}."
            r2 = (p - m).dot(p - m)
            part(
                "Stellen Sie die Koordinaten- und die Vektorgleichung des Kreises auf.",
                3,
                f"Radiusquadrat: |P−M|² = {r2} (1 BE). Koordinatenform: {(x - m).dot(x - m)} = {r2} (1 BE). Vektorform: (X−M)·(X−M) = {r2} (1 BE).",
            )
            traces = [
                ("M", [m], False),
                ("P", [p], False),
                ("Kreis", ring(m, s.sqrt(r2)), True),
            ]
        else:
            foot = m + V([0, k - 1])
            half = s.sqrt(radius**2 - (k - 1) ** 2)
            given = f"Ein Kreis mit M{pt(m)} hat Radius {radius} LE. Die Gerade y = {foot[1]} schneidet ihn."
            part(
                "Berechnen Sie die Sehnenlänge und begründen Sie die Halbierung der Sehne.",
                4,
                f"Das Lot von M trifft die Gerade in F{pt(foot)}. Der Abstand ist {k - 1} LE (1 BE).",
                f"Beide Kreispunkte haben denselben Abstand zum Mittelpunkt. Ihre rechtwinkligen Teildreiecke sind kongruent (1 BE). Nach Pythagoras ist die halbe Länge {half}, die Sehne misst {2 * half} LE (2 BE).",
            )
            traces = [
                ("Kreis", ring(m, radius), False),
                (
                    "Gerade",
                    [foot - V([radius + 1, 0]), foot + V([radius + 1, 0])],
                    False,
                ),
                ("Sehne", [foot - V([half, 0]), foot + V([half, 0])], True),
            ]
    else:
        raise KeyError(topic)
    return Exercise(given, parts, traces)


def plane_family(mode, seed):
    rng, a, u, v, n = parameters(mode, seed)
    k = rng.randint(1, 5)
    w = v + k * u
    t = s.Symbol("t", real=True)
    normal = u + t * v
    alpha = -k * u.dot(u) / v.dot(v)
    # Die ersten beiden Spannrichtungen sind orthogonal; eine Verschiebung
    # um u trennt g sicher von der parallelen Ebene.
    b = a + u
    xyz = V(s.symbols("x y z"))
    given = f"g: {straight(b, w)}. Gegeben ist die Ebenenschar E(t): {s.expand(normal.dot(xyz - a))} = 0, t ∈ ℝ."
    parts = [
        (
            "Bestimmen Sie den Parameter, für den g parallel zur Ebene verläuft. Untersuchen Sie, ob g darin liegt.",
            5,
            [
                f"Die Normalen der Schar sind n(t) = {pt(normal)}. Für parallele Richtung muss n(t) · {pt(w)} = 0 gelten (1 BE).",
                f"Es folgt {s.expand(normal.dot(w))} = 0 und damit t = {alpha} (2 BE).",
                f"Die Probe mit dem Stützpunkt von g liefert n({alpha}) · (B−A) = {normal.subs(t, alpha).dot(b - a)} ≠ 0. Also ist g echt parallel (2 BE).",
            ],
        )
    ]
    key = normal.subs(t, alpha)
    traces = [line("g", b, w), plane("Ebene (Beispiel t = 0)", a, u)]
    label, points, _ = plane(f"Ebene (Lösung t = {alpha})", a, key)
    traces.append((label, points, True))
    if mode == AID:
        f = b - key * key.dot(b - a) / key.dot(key)
        parts.append(
            (
                "Berechnen Sie den Abstand der Geraden von der gefundenen Ebene.",
                3,
                [
                    f"Alle Punkte von g haben denselben Abstand. Verwende ihren Stützpunkt B (1 BE).",
                    f"Mit |n·(B−A)| / |n| erhältst du {(b - f).norm()} LE (2 BE).",
                ],
            )
        )
        traces.append(("Lot", [b, f], True))
    return Exercise(given, parts, traces)


HINTS = {
    "Koordinatensystem wählen": "Lege Ursprung, positive Achsenrichtungen und Einheit fest. Dieselbe Position hat in verschiedenen Systemen unterschiedliche Koordinaten.",
    "Figur zeichnen": "Übertrage jeden Punkt ins gleiche Koordinatensystem. Bei einem Parallelogramm haben gegenüberliegende, gleich orientierte Seiten denselben Verschiebungsvektor.",
    "Gleiche Pfeile erkennen": "Vergleiche Ziel minus Start für beide Pfeile. Gleiche Länge allein genügt nicht: Auch die Richtung muss übereinstimmen.",
    "Linearkombination berechnen": "Skaliere zunächst die einzelnen Vektoren. Addiere ihre Komponenten und kontrolliere die Summe durch Aneinanderlegen der Pfeile.",
    "Rechenregel begründen": "Ein Zahlenbeispiel überprüft eine Regel für einen Fall. Für eine allgemeine Begründung kannst du jede Komponente mit Variablen schreiben und ein Rechengesetz für reelle Zahlen anwenden.",
    "Lösungsmenge eines LGS": "Ein Widerspruch bedeutet keine Lösung. Bei einem konsistenten System entscheidet die Zahl der unabhängigen Gleichungen, ob Variablen frei bleiben.",
    "Orthogonalität prüfen": "Für zwei von null verschiedene Vektoren erkennst du einen rechten Winkel am verschwindenden Skalarprodukt.",
    "Winkel zwischen Vektoren": "Das Skalarprodukt ist das Produkt der beiden Längen und des Kosinus des Winkels. Das Vorzeichen unterscheidet einen spitzen von einem stumpfen Winkel.",
    "Geometrische Vektoraufgabe": "Eine Seitenhalbierende verbindet eine Ecke mit dem Mittelpunkt der gegenüberliegenden Seite. Bestimme diesen Mittelpunkt koordinatenweise.",
    "Bewegung im Raum": "Bei konstanter Geschwindigkeit ist die Verschiebung Geschwindigkeit mal Zeit. Addiere die Teilverschiebungen und berücksichtige den Startpunkt.",
    "Gerade zeichnen": "Wähle zwei verschiedene Parameter. Markiere die resultierenden Punkte und ziehe eine Gerade durch beide.",
    "Ebene zeichnen": "Vom Stützpunkt aus kannst du in zwei unabhängige Richtungen laufen. Mit jeweils einem Schritt in beiden Richtungen erhältst du die vierte Ecke eines Ebenenausschnitts.",
    "Geometrische Schnittfigur": "Bei einem Schnitt parallel zur Grundfläche werden alle Seitenkanten im gleichen Verhältnis geteilt. Bestimme dieses Verhältnis zuerst an der Kante mit dem gegebenen Punkt.",
    "Kreisgleichung aufstellen": "Im Ausdruck (x−m₁)²+(y−m₂)² stehen die Koordinaten des Mittelpunkts. Der Wert auf der rechten Seite ist der quadrierte Abstand vom Mittelpunkt zu einem Kreispunkt.",
    "Tangente im Berührpunkt": "Der Radius im Berührpunkt ist eine Normale der gesuchten Tangente. Der Berührpunkt selbst liegt auf der Tangente.",
    "Tangenten durch äußeren Punkt": "Suche die noch unbekannten Berührpunkte. Sie liegen auf dem Kreis und ihre Radien stehen senkrecht zur jeweiligen Verbindung zum äußeren Punkt.",
    "Sehnenlänge bestimmen": "Das Lot vom Mittelpunkt auf die Sehne halbiert sie. Radius, Mittelpunktabstand und halbe Sehne bilden ein rechtwinkliges Dreieck.",
}
