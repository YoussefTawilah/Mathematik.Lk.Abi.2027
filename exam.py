from basics import Exercise, V, pt
from space import parameters, eq
from geometry import FREE


def exam(mode, seed):
    rng, a, u, v, n = parameters(mode, seed)
    k = rng.randint(2, 4)
    if mode == FREE:
        b = a + k * u
        p = a + n
        given = f"Eine Gerade g geht durch A{pt(a)} und B{pt(b)}. Gegeben ist außerdem der Punkt P{pt(p)}."
        parts = [
            (
                "Zeigen Sie, dass A der Lotfuß von P auf g ist.",
                2,
                [
                    f"AB = {pt(b - a)} und AP = {pt(p - a)} haben das Skalarprodukt {(b - a).dot(p - a)} (1 BE).",
                    "A liegt auf g und AP steht senkrecht auf g. Damit ist A der Lotfuß (1 BE).",
                ],
            ),
            (
                "Bestimmen Sie alle Punkte Q auf g, für die das Dreieck APQ bei A rechtwinklig und gleichschenklig ist.",
                3,
                [
                    f"Es muss |AQ| = |AP| = {n.norm()} gelten (1 BE). Für Q = A + t · {pt(u)} folgt |t| = {n.norm() / u.norm()} (1 BE).",
                    f"Beide Richtungen sind möglich: Q₁{pt(a + u)}, Q₂{pt(a - u)} (1 BE).",
                ],
            ),
        ]
        return Exercise(
            given,
            parts,
            [
                ("A", [a], False),
                ("B", [b], False),
                ("P", [p], False),
                ("Dreiecke", [a + u, p, a - u, a + u], True),
            ],
        )
    # Tetrahedron with an oblique edge, height perpendicular to ABC.
    b = a + k * u
    c = a + 2 * k * v
    f = a + u + v
    h = rng.randint(2, 5)
    tip = f + h * n
    normal = (b - a).cross(c - a)
    side = (b - a).cross(tip - a)
    area = normal.norm() / 2
    height = abs(normal.dot(tip - a)) / normal.norm()
    import sympy as s

    angle = s.acos(abs(normal.dot(side)) / (normal.norm() * side.norm()))
    q = (tip + a) / 2
    given = f"Ein Pavillon wird als dreiseitige Pyramide modelliert. Seine Bodenplatte hat die Ecken A{pt(a)}, B{pt(b)}, C{pt(c)}. Die Spitze liegt bei S{pt(tip)}. Alle Koordinaten sind in Metern angegeben."
    parts = [
        (
            "Zeigen Sie, dass ABC bei A rechtwinklig ist, und berechnen Sie den Flächeninhalt der Bodenplatte.",
            4,
            [
                f"AB = {pt(b - a)}, AC = {pt(c - a)} (1 BE). Ihr Skalarprodukt ist null (1 BE).",
                f"G = |AB| · |AC| / 2 (1 BE) = {area} m² (1 BE).",
            ],
        ),
        (
            "Bestimmen Sie eine Koordinatengleichung der Bodenebene und den Lotfuß der Spitze.",
            5,
            [
                f"AB × AC = {pt(normal)} (1 BE). Durch Einsetzen von A entsteht {eq(normal, a)} (1 BE).",
                f"Lotgerade: X = S + t · {pt(n)} (1 BE). Einsetzen in die Bodenebene ergibt t = {-h} (1 BE), F{pt(f)} (1 BE).",
            ],
        ),
        (
            "Berechnen Sie das Innenvolumen des Modells.",
            3,
            [
                f"Höhe |SF| = {height} m (1 BE). V = G · |SF| / 3 (1 BE) = {s.simplify(area * height / 3)} m³ (1 BE)."
            ],
        ),
        (
            "Berechnen Sie die Neigung der Seitenfläche ABS zur Bodenplatte auf ein Zehntelgrad.",
            4,
            [
                f"Die Seitenfläche hat die Normale AB × AS = {pt(side)} (1 BE).",
                f"Der Kosinus des kleineren Ebenenwinkels ist der Betrag des normierten Skalarprodukts (1 BE): {s.simplify(s.cos(angle))} (1 BE).",
                f"Der Winkel beträgt rund {float(s.deg(angle)):.1f}° (1 BE).",
            ],
        ),
        (
            "Eine Ebene durch den Mittelpunkt von AS verläuft parallel zur Bodenplatte. Begründen Sie die Form des Schnitts und bestimmen Sie seinen Flächeninhalt.",
            4,
            [
                f"Der Punkt Q{pt(q)} halbiert AS. Die Streckung mit Zentrum S und Faktor 1/2 bildet die Bodenebene auf die Schnittebene ab (1 BE).",
                "Das Schnittdreieck hat die Mittelpunkte der drei Seitenkanten als Ecken. Es ist ähnlich zu ABC (1 BE).",
                f"Flächen skalieren quadratisch: G′ = (1/2)² · G (1 BE) = {area / 4} m² (1 BE).",
            ],
        ),
    ]
    traces = [
        ("Boden", [a, b, c, a], False),
        ("Kanten", [a, tip, b, tip, c], False),
        ("Höhe", [tip, f], True),
        ("Schnittdreieck", [q, (tip + b) / 2, (tip + c) / 2, q], True),
    ]
    return Exercise(given, parts, traces)


def shore_exam(mode, seed):
    """Zweite zusammenhängende Modellfamilie: Kreis und geradlinige Bewegung."""
    import sympy as s
    from random import Random

    rng = Random(seed)
    m = V([rng.randint(-4, 5), rng.randint(-4, 5)])
    e = V(rng.choice([(1, 0), (0, -1), (0, 1), (-1, 0)]))
    n = V([-e[1], e[0]])
    k = s.Integer(rng.randint(1, 4))
    h, r = 3 * k, 5 * k
    a = m - 6 * k * e + h * n
    f = m + h * n
    start, end = f - 4 * k * e, f + 4 * k * e
    from circles import ring

    traces = [
        ("Schutzzone", ring(m, r), False),
        ("Route", [a, a + 12 * k * e], False),
        ("Lot", [m, f], True),
        ("Eintritt", [start], True),
        ("Austritt", [end], True),
    ]
    given = f"Ein Boot fährt auf geradem Kurs X(t) = {pt(a)} + t · {pt(e)}, t ≥ 0. Die Koordinaten sind in Kilometern angegeben. Um M{pt(m)} liegt eine kreisförmige Schutzzone mit Radius {r} km."
    if mode == FREE:
        return Exercise(
            given,
            [
                (
                    "Zeigen Sie, dass der Kurs die Schutzzone durchquert.",
                    3,
                    [
                        f"Für t = {6 * k} liegt das Boot in F{pt(f)} (1 BE). Der Abstand MF ist {h} km (1 BE) und kleiner als {r} km. Der Start liegt außerhalb, denn |A − M|² = {(a - m).dot(a - m)} > {r * r} (1 BE)."
                    ],
                ),
                (
                    "Berechnen Sie die Länge des Kursabschnitts innerhalb der Zone.",
                    2,
                    [
                        f"MF steht senkrecht auf dem Kurs. Die halbe Sehnenlänge ist nach Pythagoras √({r * r} − {h * h}) = {4 * k} km (1 BE). Die ganze Strecke misst {8 * k} km (1 BE)."
                    ],
                ),
            ],
            traces,
        )
    speed = rng.choice([6, 8, 12, 15])
    tangent = start - m
    coords = V(s.symbols("x y"))
    return Exercise(
        given,
        [
            (
                "Geben Sie die Kreisgleichung an und zeigen Sie, dass das Boot außerhalb der Zone startet.",
                3,
                [
                    f"(X − M) · (X − M) = {r * r} (1 BE). Das Abstandsquadrat am Start beträgt {(a - m).dot(a - m)} (1 BE), also mehr als {r * r} (1 BE)."
                ],
            ),
            (
                "Bestimmen Sie Ein- und Austrittspunkt und die zugehörigen Wegparameter.",
                5,
                [
                    f"Einsetzen in die Kreisgleichung liefert (t − {6 * k})² + {h * h} = {r * r} (2 BE).",
                    f"Nach dem Wurzelziehen gilt t − {6 * k} = ±{4 * k} (1 BE). Die Parameter sind {2 * k}, {10 * k}, die Punkte sind {pt(start)}, {pt(end)} (2 BE).",
                ],
            ),
            (
                f"Das Boot fährt mit {speed} km/h. Berechnen Sie die Aufenthaltsdauer in Minuten.",
                3,
                [
                    f"Innerhalb der Zone legt das Boot {8 * k} km zurück (1 BE). Dauer in Stunden: {8 * k}/{speed} (1 BE). Umgerechnet sind das {480 * k / speed} Minuten (1 BE)."
                ],
            ),
            (
                "Bestimmen Sie die Tangente an die Schutzzone im Eintrittspunkt und begründen Sie Ihre Wahl der Normalen.",
                4,
                [
                    f"Der Radiusvektor {pt(tangent)} steht senkrecht zur Tangente (1 BE). Der Eintrittspunkt ist ihr Stützpunkt (1 BE).",
                    f"Normalenform: (X − Eintrittspunkt) · {pt(tangent)} = 0 (1 BE). Daraus folgt {s.expand(tangent.dot(coords - start))} = 0 (1 BE).",
                ],
            ),
            (
                "Der Kurs wird parallel in Richtung von M verschoben. Bestimmen Sie alle positiven Verschiebungsweiten, bei denen der neue Kurs den Kreis genau einmal berührt. Erläutern Sie die Rechnung.",
                5,
                [
                    f"Der Start liegt in Fahrtrichtung vor dem Lotfuß. Der seitliche Abstand zum Zentrum ist zunächst {h} km (1 BE).",
                    f"Bei seitlicher Verschiebung um w wird der Abstand |{h} − w| (1 BE). Berührung verlangt |{h} − w| = {r} (1 BE).",
                    f"Die Gleichung liefert w = {h - r} oder {h + r} (1 BE). Positiv ist nur {h + r} km (1 BE).",
                ],
            ),
        ],
        traces,
    )
