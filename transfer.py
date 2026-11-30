"""Eigene Transferaufgaben, konstruiert aus exakten Modellparametern."""

from secrets import randbits
import sympy as s
from basics import Exercise, pt
from space import parameters, plane, eq
from geometry import FREE
from exam import exam, shore_exam

NEW = 1 << 48


def new_seed(previous=None):
    # Alle alten Startwerte bleiben für gespeicherte Versuche interpretierbar.
    family = randbits(2) if previous is None else (previous % 4 + 1) % 4
    return NEW + (randbits(45) << 2) + family


def family(seed):
    return seed % (4 if seed >= NEW else 2)


def generate_exam(mode, seed):
    return (exam, shore_exam, section_exam, distance_exam)[family(seed)](mode, seed)


def section_exam(mode, seed):
    rng, m, u, v, n = parameters(mode, seed)
    h, k, l = [s.Integer(rng.randint(2, 6)) for _ in range(3)]
    a, b = m - u, m + u
    c, top = m + h * v - k * n, m + h * v + l * n
    t = s.Symbol("t", real=True)
    q = c + t * (top - c)
    optimum = k / (k + l)
    f = q.subs(t, optimum)
    if mode == FREE:
        given = f"A{pt(a)}, B{pt(b)}, C{pt(c)}. Die Ebene E enthält das Dreieck ABC."
        normal = (b - a).cross(c - a)
        parts = [
            (
                "Zeigen Sie, dass ABC gleichschenklig ist.",
                2,
                [
                    f"|AC|² = {(c - a).dot(c - a)} und |BC|² = {(c - b).dot(c - b)} (1 BE). Die positiven Längen stimmen überein (1 BE)."
                ],
            ),
            (
                "Bestimmen Sie eine Koordinatengleichung von E.",
                3,
                [
                    f"AB = {pt(b - a)}, AC = {pt(c - a)} (1 BE). Ihr Kreuzprodukt ist {pt(normal)} (1 BE). Mit A ergibt sich {eq(normal, a)} (1 BE)."
                ],
            ),
        ]
        return Exercise(
            given,
            parts,
            [
                ("A", [a], False),
                ("B", [b], False),
                ("C", [c], False),
                ("Dreieck", [a, b, c, a], True),
            ],
        )
    cross = (b - a).cross(q - a)
    square = s.factor(cross.dot(cross) / 4)
    area = s.sqrt(square.subs(t, optimum))
    volume = abs((b - a).cross(c - a).dot(top - a)) / 6
    given = f"Ein Tetraeder hat die Eckpunkte A{pt(a)}, B{pt(b)}, C{pt(c)} und S{pt(top)}. Auf CS liegt Q(t) = C + t·(S − C), 0 ≤ t ≤ 1."
    parts = [
        (
            "Berechnen Sie das Volumen des Tetraeders.",
            4,
            [
                f"AB × AC = {pt((b - a).cross(c - a))} (2 BE). Der Betrag des Skalarprodukts mit AS liefert das sechsfache Volumen (1 BE). V = {volume} VE (1 BE)."
            ],
        ),
        (
            "Bestimmen Sie Q(t) und begründen Sie die Grenzen für t.",
            3,
            [
                f"CS = {pt(top - c)} (1 BE). Q(t) = {pt(q)} (1 BE). Bei 0 liegt Q in C, bei 1 in S. Dazwischen durchläuft Q die Strecke (1 BE)."
            ],
        ),
        (
            "Zeigen Sie, dass der Mittelpunkt M von AB für jedes t der Lotfuß von Q(t) auf AB ist.",
            4,
            [
                f"M{pt(m)} durch Mitteln der Koordinaten (1 BE). MQ = {pt(q - m)} (1 BE).",
                f"Das Skalarprodukt MQ · AB vereinfacht sich zu {s.expand((q - m).dot(b - a))} (1 BE). M liegt auf AB, also ist M der Lotfuß (1 BE).",
            ],
        ),
        (
            "Ermitteln Sie den Parameter, für den das Schnittdreieck ABQ den kleinsten Flächeninhalt hat. Begründen Sie das Minimum.",
            6,
            [
                f"Die Höhe ist |MQ|. Damit gilt G² = |AB|²·|MQ|²/4 = {square} (2 BE).",
                f"Die Ableitung von G² lautet {s.expand(s.diff(square, t))}. Nullsetzen ergibt t = {optimum} (2 BE).",
                f"Die zweite Ableitung ist konstant {s.diff(square, t, 2)} > 0. Der kritische Wert liegt auf [0,1]. Somit liegt dort auch das Minimum der nichtnegativen Fläche G (2 BE).",
            ],
        ),
        (
            "Geben Sie den zugehörigen Punkt und die minimale Fläche an. Beschreiben Sie die Lage des Dreiecks im Körper.",
            3,
            [
                f"Einsetzen ergibt Q{pt(f)} (1 BE), G = {area} FE (1 BE). Die Schnittfläche enthält die Kante AB und trifft die gegenüberliegende Kante CS im Inneren (1 BE)."
            ],
        ),
    ]
    return Exercise(
        given,
        parts,
        [
            ("Grundfläche", [a, b, c, a], False),
            ("Seitenkanten", [a, top, b, top, c], False),
            ("Minimum", [a, b, f, a], True),
            ("Höhe im Schnitt", [m, f], True),
        ],
    )


def distance_exam(mode, seed):
    rng, a, u, v, n = parameters(mode, seed)
    k = s.Integer(rng.randint(2, 6))
    d = k * n.norm()
    p = a + k * n
    q = a - k * n
    if mode == FREE:
        given = (
            f"E: {eq(n, a)}. Die Gerade g hat die Gleichung X = {pt(a)} + t·{pt(n)}."
        )
        parts = [
            (
                "Begründen Sie die Lage von g zu E und bestimmen Sie ihren Schnittpunkt.",
                2,
                [
                    f"Die Richtung {pt(n)} ist eine Normale von E (1 BE). Der Stützpunkt erfüllt die Ebene. Also ist A{pt(a)} der einzige Schnittpunkt (1 BE)."
                ],
            ),
            (
                f"Bestimmen Sie alle Punkte auf g, die den Abstand {d} LE zu E haben.",
                3,
                [
                    f"Auf g beträgt der Abstand |t|·{n.norm()} (1 BE). Gleichsetzen liefert t = ±{k} (1 BE). Die Punkte sind {pt(p)} und {pt(q)} (1 BE)."
                ],
            ),
        ]
        return Exercise(
            given,
            parts,
            [
                plane("Ebene (E)", a, n),
                ("g", [a - (k + 1) * n, a + (k + 1) * n], False),
                ("P", [p], True),
                ("Q", [q], True),
            ],
        )
    # Ein geneigtes Dach mit einer geradlinig fahrenden Wartungskabine.
    # u und v liegen im Dach, n steht senkrecht dazu.
    b, c = a + 2 * u, a + 3 * v
    start = a + u + k * n
    w = v - n
    t = s.Symbol("t", real=True)
    x = start + t * w
    end = x.subs(t, k + 2)
    hit = x.subs(t, k)
    given = f"Eine ebene Dachfläche wird durch die unbegrenzte Ebene ABC modelliert: A{pt(a)}, B{pt(b)}, C{pt(c)}. Ein Messkopf bewegt sich auf X(t) = {pt(start)} + t·{pt(w)}, 0 ≤ t ≤ {k + 2}. Koordinaten in Metern, Zeit in Sekunden."
    parts = [
        (
            "Bestimmen Sie die Ebene des Dachs in Koordinatenform.",
            4,
            [
                f"AB = {pt(b - a)}, AC = {pt(c - a)} (1 BE). Das Kreuzprodukt ist {pt((b - a).cross(c - a))} (1 BE). Die parallele Normale {pt(n)} genügt (1 BE). Durch A ergibt sich {eq(n, a)} (1 BE)."
            ],
        ),
        (
            "Bestimmen Sie Zeitpunkt und Ort, an dem die Bahn die Dachebene trifft.",
            4,
            [
                f"Setze X(t) in n·(X−A) ein: {s.expand(n.dot(x - a))} = 0 (2 BE). Es folgt t = {k} s (1 BE) und X{pt(hit)} (1 BE)."
            ],
        ),
        (
            "Berechnen Sie den spitzen Winkel zwischen Bahn und Dachebene.",
            3,
            [
                f"Für den Geraden-Ebenen-Winkel gilt sin(α) = |w·n|/(|w|·|n|) (1 BE). Hier ist der Quotient {abs(w.dot(n)) / (w.norm() * n.norm())} (1 BE). α ≈ {float(s.deg(s.asin(abs(w.dot(n)) / (w.norm() * n.norm())))):.1f}° (1 BE)."
            ],
        ),
        (
            f"Bestimmen Sie das gesamte Zeitintervall, in dem der Abstand zur Dachebene höchstens {n.norm()} m beträgt.",
            5,
            [
                f"Normierte Abstandsbedingung: |n·(X(t)−A)|/|n| ≤ {n.norm()} (2 BE). Nach Kürzen folgt |t − {k}| ≤ 1 (1 BE).",
                f"Also {k - 1} ≤ t ≤ {k + 1}. Beide Grenzen liegen im Bewegungsintervall (2 BE).",
            ],
        ),
        (
            "Beurteilen Sie die Aussage: Beim Schnitt mit der Dachebene trifft der Messkopf das begrenzte Dachdreieck ABC.",
            4,
            [
                f"Schreibe den Schnittpunkt als A + r·AB + s·AC. Die Koeffizienten sind r = 1/2 und s = {k}/3 (2 BE).",
                f"Für das Dreieck müssen beide nichtnegativ sein und r+s ≤ 1 gelten (1 BE). Hier ist r+s = {s.Rational(1, 2) + k / 3} > 1. Die Aussage ist falsch (1 BE).",
            ],
        ),
    ]
    return Exercise(
        given,
        parts,
        [
            ("Dachdreieck", [a, b, c, a], False),
            ("Bahn", [start, end], False),
            ("Durchstoßpunkt", [hit], True),
            ("Intervall", [x.subs(t, k - 1), x.subs(t, k + 1)], True),
        ],
    )


def equal_distance(mode, seed):
    rng, a, u, v, n = parameters(mode, seed)
    k = s.Integer(rng.randint(2, 6))
    b = a + k * u
    w = u + 2 * n
    t = k / 3
    p = a + t * w
    f = p - 2 * t * n
    g = p - (t - k) * u
    given = f"E: {eq(n, a)}. H: {eq(u, b)}. Auf der Strecke X(t) = {pt(a)} + t·{pt(w)}, 0 ≤ t ≤ {k}, wird ein Punkt mit gleichem Abstand zu E und H gesucht."
    parts = [
        (
            "Leiten Sie für beide Abstände einen Term in t her.",
            3,
            [
                f"Einsetzen in die normierte Ebenengleichung liefert d(X,E) = |2t|·{n.norm()} (1 BE) und d(X,H) = |t−{k}|·{u.norm()} (1 BE). Der Betrag erfasst beide Seiten einer Ebene (1 BE)."
            ],
        ),
        (
            "Bestimmen Sie den gesuchten Punkt und begründen Sie, warum er auf der Strecke eindeutig ist.",
            3,
            [
                f"Die Normalen sind gleich lang. Im angegebenen Intervall wird die Gleichung zu 2t = {k}−t (1 BE). Sie hat genau eine Lösung t = {t} (1 BE). Einsetzen ergibt P{pt(p)} (1 BE)."
            ],
        ),
    ]
    traces = [
        plane("Ebene (E)", a, n),
        plane("Ebene (H)", b, u),
        ("Strecke", [a, a + k * w], False),
        ("P", [p], True),
        ("Lot nach E", [p, f], True),
        ("Lot nach H", [p, g], True),
    ]
    if mode != FREE:
        other = a - k * w
        parts.append(
            (
                "Untersuchen Sie, ob auf der verlängerten Geraden ein weiterer solcher Punkt liegt.",
                2,
                [
                    f"Ohne Intervallgrenze ist auch 2t = t−{k} möglich (1 BE). Der zweite Parameter t = −{k} liefert {pt(other)} (1 BE)."
                ],
            )
        )
        traces.append(("Weiterer Punkt", [other], True))
    return Exercise(given, parts, traces)
