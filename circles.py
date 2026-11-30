from math import cos, sin, tau
from random import Random
import sympy as s
import plotly.graph_objects as go
from basics import Exercise, V, pt
from geometry import AID

IDEAS = {
    "Kreisgleichungen": "Alle Kreispunkte haben denselben Abstand vom Mittelpunkt. Quadriere diese Abstandsbedingung. In einer ausmultiplizierten Gleichung helfen quadratische Ergänzungen, Mittelpunkt und Radius wieder sichtbar zu machen.",
    "Punkt und Kreis": "Vergleiche das Quadrat des Mittelpunktabstands mit dem Radiusquadrat. So kannst du innen, außen und auf dem Kreis ohne Wurzel unterscheiden.",
    "Gerade und Kreis": "Setze den Geradenterm in die Kreisgleichung ein. Zwei verschiedene reelle Parameter gehören zu einer Sekante, ein doppelter Wert zur Tangente und keine reelle Lösung zur Passante.",
    "Kreis und Kreis": "Vergleiche den Mittelpunktabstand mit der Summe und der absoluten Differenz der Radien. Bei zwei Schnittpunkten kannst du die Kreisgleichungen subtrahieren. Die quadratischen Terme fallen weg.",
    "Kreistangenten": "Im Berührpunkt steht der Radius senkrecht auf der Tangente. Für Tangenten durch einen äußeren Punkt müssen der Berührpunkt auf dem Kreis und die Orthogonalitätsbedingung gleichzeitig erfüllt sein.",
    "Anwendungen mit Kreisen": "Ein kreisförmiger Empfangsbereich enthält alle Punkte, deren Abstand zur Station höchstens der Reichweite entspricht. Die Schnittpunkte einer Route mit dem Rand sind Eintritts- und Austrittspunkt.",
}


def ring(center, radius):
    points = [
        tuple(
            float(center[j]) + float(radius) * f(tau * i / 96)
            for j, f in enumerate((cos, sin))
        )
        for i in range(97)
    ]
    return points


def circle_plot(ex, reveal, flat=False):
    fig = go.Figure()
    for name, path, hidden in ex.traces:
        if hidden and not reveal:
            continue
        x, y = zip(*[tuple(map(float, p)) for p in path])
        mode = "markers" if len(path) == 1 else "lines"
        if flat:
            point = len(path) == 1
            fig.add_scatter(
                x=x, y=y, mode="markers+text" if point else "lines", name=name,
                text=[name] if point else None, textposition="top right",
                cliponaxis=False, line=dict(width=3),
                marker=dict(size=9, line=dict(color="white", width=1.5)),
            )
        else:
            fig.add_scatter3d(x=x, y=y, z=[0]*len(x), mode=mode, name=name,
                              line=dict(width=6), marker=dict(size=5))
    fig.update_layout(
        xaxis_title="x",
        yaxis_title="y",
        height=430,
        yaxis=dict(scaleanchor="x", scaleratio=1),
        margin=dict(l=15, r=10, t=10, b=10),
        legend=dict(orientation="h"),
    )
    return fig


def circles(topic, mode, seed, external=None):
    rng = Random(seed)
    bound = 8 if mode == AID else 4
    m = V([rng.randint(-bound, bound), rng.randint(-bound, bound)])
    e = V(rng.choice([(1, 0), (0, 1), (-1, 0), (0, -1)]))
    v = V([-e[1], e[0]])
    r = s.Integer(rng.randint(2, 6))
    x = V(s.symbols("x y"))
    poly = (x - m).dot(x - m)
    equation = f"{s.sstr(poly).replace('**2', '²')} = {r * r}"
    traces = [("Kreis K", ring(m, r), False)]
    parts = []

    def part(prompt, be, *steps):
        parts.append((prompt, be, list(steps)))

    if topic == "Kreisgleichungen":
        given = f"Kreis K: {s.expand(poly - r * r)} = 0."
        part(
            "Bestimmen Sie Mittelpunkt und Radius und geben Sie die Kreisgleichung in Vektorform an.",
            4,
            f"Ergänze die Quadrate beider Koordinaten: {equation} (2 BE).",
            f"M{pt(m)}, Radius {r} LE (1 BE). Vektorform: (X − M) · (X − M) = {r * r} (1 BE).",
        )
        traces.append(("M", [m], True))
    elif topic == "Punkt und Kreis":
        pos = rng.choice([r - 1, r, r + 1])
        p = m + pos * e
        given = f"K: {equation}. P{pt(p)}."
        state = "innen" if pos < r else "auf dem Kreis" if pos == r else "außen"
        part(
            "Untersuchen Sie die Lage von P zum Kreis und begründen Sie Ihre Entscheidung.",
            3,
            f"P − M = {pt(p - m)} (1 BE). Das Abstandsquadrat ist {pos**2}, das Radiusquadrat {r * r} (1 BE). Ergebnis: {state} (1 BE).",
        )
        traces += [("P", [p], False), ("Radiusrichtung", [m, p], True)]
    elif topic in ("Gerade und Kreis", "Anwendungen mit Kreisen"):
        model = topic == "Anwendungen mit Kreisen"
        offset = rng.choice([0, r - 1] if model else [0, r - 1, r, r + 1])
        start = m + offset * v - (r + 2) * e
        rad = r * r - offset**2
        given = (
            f"Eine Funkstation M{pt(m)} hat {r} km Reichweite. Ein Fahrzeug startet bei A{pt(start)} und fährt geradlinig. "
            f"Seine Position nach t Kilometern ist X = A + t · {pt(e)}, t ≥ 0."
            if model
            else f"K: {equation}. Gerade X = {pt(start)} + t · {pt(e)}."
        )
        traces.append(
            ("Route" if model else "Gerade", [start, start + (2 * r + 5) * e], False)
        )
        points = (
            []
            if rad < 0
            else [
                m + offset * v + j * e
                for j in sorted({-s.sqrt(rad), s.sqrt(rad)}, key=float)
            ]
        )
        part(
            "Bestimmen Sie Eintritt und Austritt in den Empfangsbereich."
            if model
            else "Untersuchen Sie die Lage und bestimmen Sie die Schnittmenge.",
            4,
            f"Setze die Geradengleichung ein: (t − {r + 2})² + {offset**2} = {r * r} (1 BE). Also (t − {r + 2})² = {rad} (1 BE).",
            (
                "Keine reelle Lösung. Die Gerade ist eine Passante."
                if not points
                else (
                    "Ein doppelter Parameter, also Tangente. "
                    if len(points) == 1
                    else "Zwei Parameter, also Sekante. "
                )
                + "Einsetzen ergibt "
                + ", ".join(f"t = {e.dot(p - start)} bei {pt(p)}" for p in points)
            )
            + " (2 BE).",
        )
        for i, p in enumerate(points):
            traces.append((f"S{i + 1}", [p], True))
        if model:
            part(
                "Berechnen Sie die Länge der Strecke mit Empfang.",
                2,
                f"Die Differenz der beiden Wegparameter entspricht wegen |u| = 1 der Streckenlänge (1 BE). Sie beträgt {(points[-1] - points[0]).norm()} km (1 BE).",
            )
    elif topic == "Kreis und Kreis":
        r2 = r if rng.choice([True, False]) else r + 2
        d = s.Integer(
            rng.choice(
                [0, abs(r - r2), abs(r - r2) + 1, r + r2 - 1, r + r2, r + r2 + 1]
            )
        )
        m2 = m + d * e
        given = f"K₁: M{pt(m)}, Radius {r}. K₂: N{pt(m2)}, Radius {r2}."
        traces.append(("Kreis K₂", ring(m2, r2), False))
        if d == 0 or d > r + r2 or d < abs(r - r2):
            result = (
                "Beide Kreise stimmen überein. Jeder Kreispunkt ist gemeinsam."
                if d == 0 and r == r2
                else "Die Schnittmenge ist leer."
            )
            part(
                "Untersuchen Sie die Lage und geben Sie die Schnittmenge an.",
                3,
                f"Mittelpunktabstand d = {d} (1 BE). Radiendifferenz und -summe sind {abs(r - r2)} und {r + r2} (1 BE). {result} (1 BE).",
            )
        else:
            l = (r * r - r2 * r2 + d * d) / (2 * d)
            b = s.sqrt(r * r - l * l)
            pts = [m + l * e + j * v for j in sorted({b, -b}, key=float)]
            part(
                "Berechnen Sie die gemeinsamen Punkte und beschreiben Sie die Lage.",
                5,
                f"Die Richtung von M nach N ist e = {pt(e)}. Schreibe einen Schnittpunkt als M + a·e + b·{pt(v)} (1 BE).",
                f"Aus a²+b²={r * r} und (a−{d})²+b²={r2 * r2} folgt durch Subtraktion a = {l} (2 BE).",
                f"b² = {r * r - l * l}. Einsetzen ergibt "
                + ", ".join(pt(p) for p in pts)
                + " (1 BE).",
                (
                    "Die Kreise berühren sich."
                    if b == 0
                    else "Die Kreise schneiden sich in zwei Punkten."
                )
                + " (1 BE).",
            )
            traces += [(f"S{i + 1}", [p], True) for i, p in enumerate(pts)]
    elif topic == "Kreistangenten":
        outer = mode == AID if external is None else external
        p = m + (2 * r if outer else r) * e
        given = f"K: {equation}. P{pt(p)}."
        pts = (
            [p]
            if not outer
            else [m + r * e / 2 + j * s.sqrt(3) * r * v / 2 for j in (-1, 1)]
        )
        steps = (
            [
                f"Für den Berührpunkt T gelten |T − M|² = {r * r} und (T − M) · (P − T) = 0 (2 BE)."
            ]
            if outer
            else [
                f"Der Radiusvektor ist P − M = {pt(p - m)}. Er ist eine Normale der Tangente (1 BE)."
            ]
        )
        if outer:
            steps.append(
                f"Schreibe T = M + a·{pt(e)} + b·{pt(v)}. Die Bedingungen ergeben {2 * r}a = {r * r}, also a = {r / 2} und b = ±{s.sqrt(3) * r / 2} (2 BE)."
            )
        traces.append(("P", [p], False))
        for i, T in enumerate(pts):
            normal = T - m
            direction = V([-normal[1], normal[0]])
            steps.append(
                f"T{pt(T)}: Tangente {s.expand(normal.dot(x - T))} = 0 (1 BE)."
            )
            traces += [
                (f"Tangente {i + 1}", [T - 2 * direction, T + 2 * direction], True),
                (f"Berührpunkt {i + 1}", [T], True),
            ]
        part(
            "Bestimmen Sie alle Tangentengleichungen durch P und begründen Sie Ihren Ansatz.",
            6 if outer else 2,
            *steps,
        )
    else:
        raise KeyError(topic)
    if mode == AID and topic in (
        "Kreisgleichungen",
        "Punkt und Kreis",
        "Gerade und Kreis",
        "Kreis und Kreis",
        "Anwendungen mit Kreisen",
    ):
        shift = V([rng.randint(1, 4), -2])
        part(
            f"Der gesamte Aufbau wird um {pt(shift)} verschoben. Bestimmen Sie die neue Gleichung des ersten Kreises.",
            2,
            f"Der neue Mittelpunkt ist M′{pt(m + shift)} (1 BE). Der Radius bleibt gleich. Damit gilt {(x - m - shift).dot(x - m - shift)} = {r * r} (1 BE).",
        )
    return Exercise(given, parts, traces)
