"""Zusätzliche Aufgaben zu Lösbarkeitsfällen, Spiegelungen und Rechenregeln."""

import sympy as s
from basics import Exercise, V, pt
from geometry import AID
from space import plane, parameters, straight


def additional(topic, mode, seed):
    rng, a, u, v, n = parameters(mode, seed)
    if topic == "Lineare Gleichungssysteme":
        first = u
        second = v
        third = first + second
        offset = rng.choice([0, 1])
        planes = [plane("Ebene (1)", a, first), plane("Ebene (2)", a, second)]
        third_a = a + third * offset / third.dot(third)
        planes.append(plane("Ebene (3)", third_a, third))
        xyz = V(s.symbols("x y z"))
        given = "  \n".join(
            f"({i}) {normal.dot(xyz)} = {rhs}"
            for i, normal, rhs in [
                (1, first, first.dot(a)),
                (2, second, second.dot(a)),
                (3, third, third.dot(a) + offset),
            ]
        )
        steps = [
            f"Addiere (1) und (2). Links entsteht {third.dot(xyz)}, rechts {third.dot(a)} (1 BE)."
        ]
        if offset:
            steps.append(
                f"(3) fordert für die gleiche linke Seite {third.dot(a) + offset}. Das ist ein Widerspruch. Die Lösungsmenge ist leer (2 BE)."
            )
        else:
            family = next(
                iter(s.linsolve([first.dot(xyz - a), second.dot(xyz - a)], tuple(xyz)))
            )
            steps.append(
                f"(3) ist die Summe der ersten Gleichungen. Diese sind unabhängig. Ein Parameter bleibt frei (2 BE)."
            )
            steps.append(
                f"Durch Auflösen ergibt sich die Lösungsfamilie {pt(family)} (1 BE)."
            )
        return Exercise(
            given,
            [
                (
                    "Untersuchen Sie die Lösbarkeit und beschreiben Sie die gesamte Lösungsmenge.",
                    3 if offset else 4,
                    steps,
                )
            ],
            planes,
        )
    if topic == "Vektoren und Verschiebungen":
        b = a + u
        given = f"A{pt(a)}, B{pt(b)}."
        parts = [
            (
                "Bestimmen Sie Ortsvektor und Gegenvektor zum Ortsvektor von A. Zeigen Sie, welcher Vektor bei ihrer Addition entsteht.",
                3,
                [
                    f"Der Ortsvektor reicht vom Ursprung bis A: {pt(a)} (1 BE). Der Gegenvektor lautet {pt(-a)} (1 BE). Koordinatenweise Addition liefert den Nullvektor {pt(a - a)} (1 BE)."
                ],
            )
        ]
        if mode == AID:
            parts.append(
                (
                    "Zeigen Sie, dass die Verschiebung von A nach B unabhängig von der Wahl des Ursprungs ist.",
                    2,
                    [
                        f"Beim Verschieben des Ursprungs um einen Vektor w werden die Ortsvektoren a − w und b − w (1 BE). Ihre Differenz ist b − a = {pt(b - a)} (1 BE)."
                    ],
                )
            )
        return Exercise(
            given,
            parts,
            [
                ("Ortsvektor", [0 * a, a], False),
                ("B", [b], False),
                ("Gegenvektor", [0 * a, -a], True),
            ],
        )
    if topic == "Gerade und Ebene":
        h = rng.randint(1, 4)
        p = a + h * n
        given = f"Eine Spiegelebene ist durch die Normale {pt(n)} und den Punkt A{pt(a)} gegeben. P{pt(p)} wird an ihr gespiegelt."
        parts = [
            (
                "Berechnen Sie den Bildpunkt und weisen Sie die Spiegelungseigenschaften nach.",
                5,
                [
                    f"Die Lotgerade durch P hat die Gleichung {straight(p, n)} (1 BE).",
                    f"Einsetzen in n · (X − A) = 0 liefert t = {-h}. Damit ist F{pt(a)} der Lotfuß (1 BE).",
                    f"Der Bildpunkt liegt auf der Gegenseite: P′ = 2F − P = {pt(2 * a - p)} (1 BE).",
                    "F ist der Mittelpunkt von PP′ und liegt in der Ebene (1 BE). PP′ ist parallel zur Normalen (1 BE).",
                ],
            )
        ]
        return Exercise(
            given,
            parts,
            [
                plane("Ebene (E)", a, n),
                ("P", [p], False),
                ("Spiegelstrecke", [p, 2 * a - p], True),
            ],
        )
    raise KeyError(topic)
