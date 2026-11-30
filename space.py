from random import Random
import sympy as s
from basics import Exercise, V, pt
from geometry import AID

XYZ = V(s.symbols("x y z"))
IDEAS = {
    "Ebenen darstellen": "Zwei unabhängige Spannvektoren liefern alle Richtungen in einer Ebene. Ihr Kreuzprodukt liefert einen Normalenvektor. Für jeden Ebenenpunkt ist das Skalarprodukt der Normalen mit seiner Verschiebung vom Stützpunkt null.",
    "Hesse-Normalenform": "Teile beide Seiten der Koordinatengleichung durch die Länge des Normalenvektors. Jetzt misst die linke Seite die Projektion auf eine Einheitsnormale. Die Betragsdifferenz zum normierten Ebenenwert ist der Abstand.",
    "Gerade und Gerade": "Prüfe zuerst, ob die Richtungsvektoren parallel sind. Bei parallelen Richtungen entscheidet die Punktprobe. Sonst suche ein gemeinsames Parameterpaar. Im Raum können zwei nichtparallele Geraden ohne Schnittpunkt verlaufen.",
    "Gerade und Ebene": "Das Skalarprodukt von Geradenrichtung und Ebenennormale zeigt, ob die Gerade parallel zur Ebene verläuft. Setze die Gerade ein. Eine eindeutige Lösung bedeutet Durchstoßpunkt, eine Identität bedeutet enthaltene Gerade.",
    "Ebene und Ebene": "Parallele Normalen bedeuten parallele oder identische Ebenen. Bei unabhängigen Normalen entsteht eine Schnittgerade. Ihr Richtungsvektor steht senkrecht auf beiden Normalen.",
    "Schnittwinkel": "Für zwei Geraden vergleichst du die Richtungen, für zwei Ebenen die Normalen. Beim Winkel zwischen Gerade und Ebene brauchst du den Ergänzungswinkel zum Winkel zwischen Richtung und Normale. Beträge liefern den kleineren Winkel.",
    "Abstand Punkt–Gerade": "Der nächstgelegene Geradenpunkt ist der Lotfuß. Sein Verbindungsvektor zum Ausgangspunkt steht senkrecht auf der Geradenrichtung. Das liefert eine Gleichung für den Geradenparameter.",
    "Abstand Gerade–Gerade": "Bei sich schneidenden oder identischen Geraden ist der Abstand null. Bei parallelen Geraden genügt ein Punkt–Gerade-Abstand. Bei windschiefen Geraden projizierst du die Verbindung der Stützpunkte auf eine gemeinsame Einheitsnormale.",
    "Figuren, Körper und Modelle": "Bestimme zuerst Grundfläche und senkrechte Höhe. Eine schräge Seitenkante darfst du nur dann als Höhe einsetzen, wenn ihre Richtung senkrecht zur Grundfläche steht.",
}


def eq(n, a):
    return f"{s.sstr(n.dot(XYZ)).replace('*', '·')} = {n.dot(a)}"


def line(name, a, u, hidden=False):
    return name, [a - 4 * u, a + 4 * u], hidden


def plane(name, a, n):
    u, v = n.T.nullspace()
    u, v = 6 * u / u.norm(), 6 * v / v.norm()
    return (
        name,
        [a + i * u + j * v for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]],
        False,
    )


def straight(a, u, var="t"):
    return f"X = {pt(a)} + {var} · {pt(u)}"


def parameters(mode, seed):
    r = Random(seed)
    bound = 6 if mode == AID else 3
    a = V([r.randint(-bound, bound) for _ in range(3)])
    axes = list(s.eye(3).columnspace())
    r.shuffle(axes)
    u = V(axes[0] + r.choice([-1, 1]) * axes[1])
    v = V(axes[2])
    n = u.cross(v)
    return r, a, u, v, n


def spatial(topic, mode, seed, angle_case=None):
    r, a, u, v, n = parameters(mode, seed)
    k = r.choice([-3, -2, 1, 2, 3])
    h = r.randint(2, 5)
    traces, parts = [], []

    def part(prompt, be, *steps):
        parts.append((prompt, be, list(steps)))

    if topic == "Ebenen darstellen":
        b, c = a + k * u, a + h * v
        normal = (b - a).cross(c - a)
        given = f"A{pt(a)}, B{pt(b)}, C{pt(c)}."
        part(
            "Bestimmen Sie eine Parameter- und eine Koordinatengleichung der Ebene ABC.",
            5,
            f"Von A aus liefern B − A = {pt(b - a)} und C − A = {pt(c - a)} die Spannrichtungen (1 BE).",
            f"X = {pt(a)} + r · {pt(b - a)} + t · {pt(c - a)} (1 BE).",
            f"Das Kreuzprodukt ist {pt(normal)} (1 BE). Normalenform: n · (X − A) = 0 (1 BE). Ausmultiplizieren ergibt {eq(normal, a)} (1 BE).",
        )
        traces = [("A", [a], False), ("B", [b], False), ("C", [c], False)]
        name, path, _ = plane("Ebene (ABC)", a, n)
        traces.append((name, path, True))
    elif topic == "Hesse-Normalenform":
        dim = r.choice([2, 3])
        if dim == 2:
            n = V([r.choice([3, -3]), 4, 0])
            a = V([a[0], a[1], 0])
        else:
            n = u + 2 * v
        p = a + k * n
        given = f"{'Gerade in der xy-Ebene (z = 0)' if dim == 2 else 'Ebene E'}: {eq(n, a)}. Punkt P{pt(p)}."
        normal = n if n.dot(a) >= 0 else -n
        part(
            "Geben Sie die Hesse-Normalenform an und berechnen Sie den Abstand von P.",
            4,
            f"Die Länge der Normalen ist {normal.norm()} (1 BE). Normiere beide Seiten, mit nichtnegativer rechter Seite (1 BE).",
            f"{pt(normal / normal.norm())} · X = {normal.dot(a) / normal.norm()} (1 BE). Einsetzen von P und Betrag liefern {abs(normal.dot(p - a)) / normal.norm()} LE (1 BE).",
        )
        traces = [
            line("Gerade", a, V([-n[1], n[0], 0]))
            if dim == 2
            else plane("Ebene (E)", a, n),
            ("P", [p], False),
            ("Lot", [p, a], True),
        ]
    elif topic in ("Gerade und Gerade", "Abstand Gerade–Gerade"):
        case = r.choice(["identisch", "echt parallel", "schneidend", "windschief"])
        parallel = case in ("identisch", "echt parallel")
        w = 2 * u if parallel else v
        shift = h * n if case in ("echt parallel", "windschief") else 0 * n
        f = a + k * u
        b = f + shift - w
        delta = b - a
        cross = u.cross(w)
        dist = (
            delta.cross(u).norm() / u.norm()
            if parallel
            else abs(delta.dot(cross)) / cross.norm()
        )
        given = f"g: {straight(a, u)}. h: {straight(b, w, 'r')}."
        if parallel:
            explain = f"w = 2u. Das Kreuzprodukt (B − A) × u = {pt(delta.cross(u))} entscheidet, ob B auf g liegt."
        else:
            explain = f"u × w = {pt(cross)}. (B − A) · (u × w) = {delta.dot(cross)}. Nur beim Wert null liegen die Geraden in einer Ebene."
        part(
            "Untersuchen Sie die Lage und geben Sie die Schnittmenge an.",
            4,
            explain + " (2 BE).",
            f"Lage: {case} (1 BE). Schnittmenge: "
            + (
                {
                    "identisch": "die gesamte Gerade g",
                    "schneidend": f"der Punkt {pt(f)} (t = {k}, r = 1)",
                }.get(case, "leere Menge")
            )
            + " (1 BE).",
        )
        traces = [line("g", a, u), line("h", b, w)]
        if case=="schneidend":
            traces.append(("Schnittpunkt",[f],True))
        if topic.startswith("Abstand") or mode == AID:
            formula = (
                "|(B − A) × u| / |u|" if parallel else "|(B − A) · (u × w)| / |u × w|"
            )
            part(
                "Berechnen Sie den Abstand der Geraden.",
                2,
                f"Passend zur Lage gilt d = {formula} (1 BE). Einsetzen ergibt {dist} LE (1 BE).",
            )
            traces.append(("Kürzeste Verbindung", [f, f + shift], True))
    elif topic == "Gerade und Ebene":
        case = r.choice(["Durchstoßpunkt", "parallel", "enthalten"])
        w = u + n if case == "Durchstoßpunkt" else u
        b = a - k * w + (n if case == "parallel" else 0 * n)
        given = f"g: {straight(b, w)}. E: {eq(n, a)}."
        result = {
            "Durchstoßpunkt": f"t = {k}, gemeinsamer Punkt {pt(a)}",
            "parallel": "Widerspruch, Schnittmenge leer",
            "enthalten": "Identität, die gesamte Gerade liegt in E",
        }[case]
        part(
            "Bestimmen Sie die Schnittmenge und begründen Sie die Lage.",
            4,
            f"Setze den Geradenterm in die Ebene ein (1 BE): {n.dot(b)} + t · ({n.dot(w)}) = {n.dot(a)} (1 BE).",
            f"Auswertung: {result} (2 BE).",
        )
        traces = [line("g", b, w), plane("Ebene (E)", a, n)]
        if case == "Durchstoßpunkt":
            traces.append(("Schnittpunkt", [a], True))
    elif topic == "Ebene und Ebene":
        case = r.choice(["identisch", "parallel", "schneidend"])
        m = n + v if case == "schneidend" else 2 * n
        b = a + (k * n if case == "parallel" else 0 * n)
        given = f"E: {eq(n, a)}. H: {eq(m, b)}."
        traces = [plane("Ebene (E)", a, n), plane("Ebene (H)", b, m)]
        if case == "schneidend":
            direction = n.cross(m)
            # Obtain a base point from the displayed system, independent of the construction.
            system = s.linsolve([n.dot(XYZ - a), m.dot(XYZ - b)], tuple(XYZ))
            family = next(iter(system))
            base = V(family).subs({x: 0 for x in XYZ})
            part(
                "Untersuchen Sie die Lage und bestimmen Sie die Schnittmenge.",
                5,
                f"Die Normalen sind unabhängig. Das Kreuzprodukt {pt(direction)} gibt die Richtung (2 BE).",
                f"Löse beide Gleichungen gemeinsam: {pt(family)}. Setze den freien Parameter auf null. Das ergibt {pt(base)} (2 BE).",
                f"Schnittgerade: {straight(base, direction)} (1 BE).",
            )
            traces.append(line("Schnittgerade", a, direction, True))
        else:
            part(
                "Untersuchen Sie die Lage und bestimmen Sie die Schnittmenge.",
                3,
                f"Die zweite Normale ist das Doppelte der ersten (1 BE). Vergleiche die rechten Seiten: 2 · ({n.dot(a)}) = {2 * n.dot(a)}, die zweite rechte Seite ist {m.dot(b)} (1 BE).",
                (
                    "Beide Gleichungen beschreiben dieselbe Ebene. Schnittmenge ist E."
                    if case == "identisch"
                    else "Die Ebenen sind echt parallel. Die Schnittmenge ist leer."
                )
                + " (1 BE).",
            )
    elif topic == "Schnittwinkel":
        case = r.randrange(3) if angle_case is None else angle_case
        m = u + n + v if mode == AID else u + n
        if angle_case is not None:
            m = r.randint(1,4)*u + r.randint(1,3)*n + (v if mode==AID else 0*v)
        # Nonzero perpendicular vectors u and n have equal length.
        p, q = (u, m) if case == 0 else (n, m)
        ratio = abs(p.dot(q)) / (p.norm() * q.norm())
        angle = s.asin(ratio) if case == 1 else s.acos(ratio)
        given = [
            f"g: {straight(a, u)}. h: {straight(a, m, 'r')}.",
            f"E: {eq(n, a)}. g: {straight(a, m)}.",
            f"E: {eq(n, a)}. H: {eq(m, a)}.",
        ][case]
        traces = [
            [line("g", a, u), line("h", a, m)],
            [plane("Ebene (E)", a, n), line("g", a, m)],
            [plane("Ebene (E)", a, n), plane("Ebene (H)", a, m)],
        ][case]
        part(
            "Berechnen Sie den kleineren Schnittwinkel und begründen Sie die Wahl der Winkelfunktion.",
            4,
            [
                "Vergleiche beide Geradenrichtungen mit dem Kosinus.",
                "Vergleiche die Gerade mit der Ebenennormalen. Wegen des Ergänzungswinkels verwende den Sinus.",
                "Vergleiche beide Ebenennormalen mit dem Kosinus.",
            ][case]
            + " (1 BE).",
            f"Betrag des Skalarprodukts: {abs(p.dot(q))} (1 BE). Division durch beide Längen liefert {ratio} (1 BE).",
            f"Der Winkel beträgt {s.deg(angle)}° (≈ {float(s.deg(angle)):.1f}°, 1 BE).",
        )
    elif topic == "Abstand Punkt–Gerade":
        f = a + k * u
        p = f + h * n + v
        given = f"P{pt(p)}, g: {straight(a, u)}."
        t = (p - a).dot(u) / u.dot(u)
        part(
            "Begründen Sie die Lotbedingung und stellen Sie eine Gleichung für t auf.",
            2,
            "Am Lotfuß steht die Verbindung von der Geraden zu P senkrecht auf u (1 BE).",
            f"Daher gilt (P − (A + t·u)) · u = 0, also {u.dot(p - a)} − {u.dot(u)}t = 0 (1 BE).",
        )
        part(
            "Bestimmen Sie den Parameter t und die Koordinaten des Lotfußes F.",
            2,
            f"Auflösen ergibt t = {t} (1 BE). Einsetzen in g liefert F{pt(a + t * u)} (1 BE).",
        )
        part(
            "Berechnen Sie den Abstand von P zu g.",
            1,
            f"Der Abstand ist die Länge der Lotstrecke: |P − F| = |{pt(p - f)}| = {(p - f).norm()} LE (1 BE).",
        )
        traces = [("P", [p], False), line("g", a, u), ("Lot", [p, f], True), ("Lotfuß F", [f], True)]
    elif topic == "Figuren, Körper und Modelle":
        b, c, tip = a + u, a + h * v, a + u + k * n
        given = f"Eine dreiseitige Pyramide hat die Grundfläche ABC und die Spitze S. A{pt(a)}, B{pt(b)}, C{pt(c)}, S{pt(tip)}. Eine LE entspricht einem Meter."
        area = (b - a).cross(c - a).norm() / 2
        height = abs(n.dot(tip - a)) / n.norm()
        part(
            "Berechnen Sie Grundfläche und senkrechte Höhe.",
            4,
            f"AB × AC = {pt((b - a).cross(c - a))}. Der halbe Betrag ist G = {area} m² (2 BE).",
            f"Die Grundebene hat die Normale {pt(n)}. Der Abstand |n · (S − A)| / |n| = {height} m ist die Höhe (2 BE).",
        )
        part(
            "Berechnen Sie das Volumen der Pyramide.",
            2,
            f"V = G · h / 3 (1 BE). Einsetzen ergibt {s.simplify(area * height / 3)} m³ (1 BE).",
        )
        traces = [
            ("Grundfläche", [a, b, c, a], False),
            ("Seitenkanten", [a, tip, b, tip, c], False),
            ("Höhe", [tip, b], True),
        ]
    else:
        raise KeyError(topic)
    if mode == AID:
        if topic == "Ebenen darstellen":
            p = a + k * u + h * v + n
            part(
                f"Untersuchen Sie, ob P{pt(p)} in der Ebene ABC liegt.",
                2,
                f"Setze P in die Koordinatengleichung ein. Die linke Seite ergibt {normal.dot(p)} (1 BE). Rechts steht {normal.dot(a)}. Die Werte unterscheiden sich, P liegt außerhalb (1 BE).",
            )
        elif topic == "Hesse-Normalenform":
            part(
                "Bestimmen Sie die zur Ausgangsgeraden bzw. Ausgangsebene parallele Gleichung durch P.",
                2,
                f"Übernimm die Normale {pt(n)} (1 BE). Setze P zur Bestimmung der rechten Seite ein: {eq(n, p)} (1 BE).",
            )
        elif topic == "Gerade und Ebene":
            part(
                "Bestimmen Sie die Gleichung einer zu E parallelen Ebene, die durch den Stützpunkt von g verläuft. Prüfen Sie, ob sie mit E identisch ist.",
                3,
                f"Eine passende Ebene durch B hat dieselbe Normale: {eq(n, b)} (2 BE).",
                (
                    "Die rechten Seiten sind gleich, beide Ebenen stimmen überein."
                    if n.dot(b) == n.dot(a)
                    else "Die rechten Seiten unterscheiden sich, die Ebenen sind echt parallel."
                )
                + " (1 BE).",
            )
        elif topic == "Ebene und Ebene":
            p = a + h * v
            part(
                f"Prüfen Sie, ob P{pt(p)} in beiden Ebenen liegt.",
                2,
                f"Für E: linke Seite {n.dot(p)}, gefordert {n.dot(a)}. Für H: linke Seite {m.dot(p)}, gefordert {m.dot(b)} (1 BE).",
                (
                    "Beide Gleichungen sind erfüllt."
                    if n.dot(p) == n.dot(a) and m.dot(p) == m.dot(b)
                    else "P erfüllt nicht beide Gleichungen."
                )
                + " (1 BE).",
            )
        elif topic == "Abstand Punkt–Gerade":
            part(
                "Bestimmen Sie den Spiegelpunkt von P bei einer Drehung um 180° um g.",
                3,
                "Der Lotfuß F bleibt auf der Achse fest. Er wird zum Mittelpunkt der Verbindungsstrecke von P und seinem Bild (1 BE).",
                f"P′ = F + (F − P) (1 BE) = {pt(2 * f - p)} (1 BE).",
            )
        elif topic == "Schnittwinkel":
            part(
                "Begründen Sie, warum der Wechsel zum Gegenvektor eines beteiligten Richtungs- oder Normalenvektors den Schnittwinkel unverändert lässt.",
                2,
                "Beim Vorzeichenwechsel ändert das Skalarprodukt sein Vorzeichen, der Betrag bleibt gleich (1 BE). Auch die Vektorlängen bleiben gleich, also ändert sich der Winkelwert nicht (1 BE).",
            )
        elif topic == "Figuren, Körper und Modelle":
            part(
                "Die Spitze wird parallel zur Grundebene verschoben. Begründen Sie, wie sich das Volumen verändert.",
                2,
                "Parallelverschiebung der Spitze entlang der Grundebene lässt ihren senkrechten Abstand unverändert (1 BE). Grundfläche und Höhe bleiben gleich und damit auch das Volumen (1 BE).",
            )
    if mode==AID and topic=="Abstand Punkt–Gerade":
        traces.append(("Spiegelpunkt",[2*f-p],True))
    return Exercise(given, parts, traces)
