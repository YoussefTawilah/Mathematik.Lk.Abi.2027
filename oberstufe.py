"""Parametrisierte LK-Übungen nach FLP Sachsen-Anhalt 2022, S. 65–67 und 69–70."""

from dataclasses import dataclass, field
from random import Random

import numpy as np
import plotly.graph_objects as go
import sympy as s

from lernplots import Area, Binomial, Normal
from geometry import AID

X = s.Symbol("x", real=True)
PLAN = {
    "Analysis": {
        "Grundlagen der Infinitesimalrechnung": [
            "Grenzwert im Unendlichen",
            "Grenzwert an einer Stelle",
            "Stetige Ergänzung",
            "Mittlere Änderungsrate",
            "Momentane Änderungsrate",
            "Lineare Näherung",
        ],
        "Differentialrechnung": [
            "Logarithmus ableiten",
            "Produkt- und Kettenregel",
            "Trigonometrische Funktionen ableiten",
            "Funktionsgraph aus der Ableitung",
            "Monotonie und Extrempunkte",
            "Krümmung und Wendepunkt",
            "Ableitungsgraph",
            "Tangente",
            "Normale",
            "Newtonverfahren",
            "Funktionsschar und Ortskurve",
            "Funktion aus Bedingungen",
            "Extremwert im Sachzusammenhang",
        ],
        "Integralrechnung": [
            "Stammfunktion nachweisen",
            "Logarithmische Stammfunktion",
            "Lineare Substitution",
            "Bestimmtes Integral",
            "Integralfunktion und Hauptsatz",
            "Bestand aus Änderungsrate",
            "Fläche zwischen Graphen",
            "Rotationsvolumen",
        ],
    },
    "Stochastik": {
        "Bedingte Wahrscheinlichkeit": [
            "Vierfeldertafel",
            "Vereinigung und Schnitt",
            "Bedingte Wahrscheinlichkeit berechnen",
            "Unabhängigkeit prüfen",
        ],
        "Binomial- und Normalverteilung": [
            "Bernoulli-Kette und Parameter",
            "Einzelwahrscheinlichkeit",
            "Kumulierte Wahrscheinlichkeit",
            "Erwartungswert und Streuung",
            "Binomialverteilung am Graphen",
            "Diskrete und stetige Zufallsgrößen",
            "Binomialverteilung skizzieren",
            "Normalverteilung und Parameter",
            "Intervallwahrscheinlichkeit",
        ],
        "Beurteilende Statistik": [
            "Repräsentative Stichprobe",
            "Stichproben simulieren",
            "Prognoseintervall",
            "Punktschätzung",
            "Konfidenzintervall",
        ],
    },
}
L = s.latex


@dataclass
class Task:
    given: str
    figures: list = field(default_factory=list)
    parts: list = field(default_factory=list)

    visual: object = None
    visual_after_solution: bool = False
    axis_titles: tuple = ()

    def ask(self, prompt, marks, explanation, formula):
        self.parts.append((prompt, marks, explanation, formula))

    def curve(self, name, expr, lo, hi, *, solution=False):
        xs = np.linspace(float(lo), float(hi), 1601)
        ys = np.broadcast_to(s.lambdify(X, expr, "numpy")(xs), xs.shape)
        self.figures.append((solution, go.Scatter(x=xs, y=ys, name=name, mode="lines")))

    def horizontal_asymptote(self, value, lo, hi):
        label=f"y = {value}"
        self.figures.append((True,go.Scatter(x=[float(lo),float(hi)],
            y=[float(value)]*2,mode="lines",line=dict(dash="dash",width=2,color="#FFBF69"),
            name=label,meta="asymptote")))

    def plot(self, reveal):
        fig = go.Figure(
            [trace for hidden, trace in self.figures if reveal or not hidden]
        )
        fig.update_layout(
            margin=dict(l=12, r=15, t=18, b=12),
            height=420,
            template="plotly_white",
            colorway=["#155579", "#A94920", "#00756B", "#644887"],
            legend=dict(orientation="h",y=-.18),
        )
        for trace in fig.data:
            if trace.name == "f" and trace.type=="scatter":
                trace.line.color="#79CBFF"
            if trace.meta == "asymptote":
                fig.add_annotation(x=trace.x[-1],y=trace.y[-1],text=trace.name,
                                   xanchor="right",yanchor="bottom",bgcolor="#111923",
                                   font=dict(size=14,color="#FFBF69"),showarrow=False)
        return fig


def analysis(topic, mode, seed):
    rng = Random(seed)
    a = s.Integer(rng.randint(1, 5 if mode == AID else 3))
    b = s.Integer(rng.randint(1, 6))
    k = s.Integer(rng.randint(1, 4))
    f = a * (X - b) ** 2 + k
    lo, hi = b - 3, b + 3
    task = Task("")
    q = task.ask
    if topic == "Grenzwert im Unendlichen":
        f = a + k / (X**2 + b)
        q(
            "Bestimmen und begründen Sie die Grenzwerte für beide Richtungen.",
            3,
            "Der Nenner wächst in beiden Richtungen unbegrenzt. Der Bruch nähert sich null.",
            rf"\lim_{{x\to-\infty}}f(x)={L(s.limit(f, X, -s.oo))},\quad\lim_{{x\to\infty}}f(x)={L(s.limit(f, X, s.oo))}",
        )
        task.horizontal_asymptote(a, -8, 8)
        lo, hi = -8, 8
    elif topic in ("Grenzwert an einer Stelle", "Stetige Ergänzung"):
        f = a * (X + b) + k
        task.given = (
            rf"f(x)=\frac{{{L(s.expand((X - b) * f))}}}{{x-{b}}},\quad x\ne {b}"
        )
        q(
            "Berechnen Sie den Grenzwert."
            if topic.startswith("Grenzwert")
            else "Bestimmen Sie den Funktionswert für eine stetige Ergänzung.",
            3,
            "Kürze den gemeinsamen Linearfaktor außerhalb der Lücke. Für Stetigkeit muss der eingesetzte Wert dem Grenzwert entsprechen.",
            rf"f(x)={L(f)}\ (x\ne {b}),\quad \lim_{{x\to {b}}}f(x)={L(f.subs(X, b))}",
        )
        for l, h in [(lo, b), (b, hi)]:
            task.curve("f", f, l, h)
        task.figures.append(
            (
                False,
                go.Scatter(
                    x=[int(b)],
                    y=[int(f.subs(X, b))],
                    mode="markers",
                    name="Definitionslücke",
                    marker=dict(symbol="circle-open", size=12),
                ),
            )
        )
        return task
    elif topic in (
        "Mittlere Änderungsrate",
        "Momentane Änderungsrate",
        "Lineare Näherung",
        "Tangente",
        "Normale",
    ):
        c = b + 1
        m = s.diff(f, X).subs(X, c)
        y = f.subs(X, c)
        line = y + m * (X - c)
        if topic == "Mittlere Änderungsrate":
            m = f.subs(X, c + 1) - y
            line = y + m * (X - c)
            q(
                f"Berechnen Sie die mittlere Änderungsrate auf [{c}; {c + 1}] und deuten Sie sie geometrisch.",
                3,
                "Die Sekante verbindet die beiden Graphenpunkte. Ihre Steigung ist die Änderung pro x-Einheit.",
                rf"m=\frac{{{L(f.subs(X, c + 1))}-{L(y)}}}{{{c + 1}-{c}}}={L(m)}",
            )
        elif topic == "Normale":
            m = -1 / m
            line = y + m * (X - c)
        if topic != "Mittlere Änderungsrate":
            q(
                f"Bestimmen Sie die momentane Änderungsrate bei x = {c} und deuten Sie diese.",
                2,
                "Setze die Stelle in die erste Ableitung ein. Das Ergebnis ist die Tangentensteigung.",
                rf"f'(x)={L(s.diff(f, X))},\quad f'({c})=2\cdot {a}\cdot({c}-{b}),\quad f'({c})={L(s.diff(f, X).subs(X, c))}",
            )
        if topic in ("Tangente", "Normale"):
            q(
                f"Ermitteln Sie die Gleichung der {topic} und ihren Anstiegswinkel im Bereich von −90° bis 90°.",
                3,
                "Nutze die Punkt-Steigungs-Form. Bei der Normalen ist die Steigung der negative Kehrwert der Tangentensteigung.",
                rf"f({c})={a}({c}-{b})^2+{k}={L(y)},\quad "
                + (rf"m_N=-\frac{{1}}{{{L(s.diff(f,X).subs(X,c))}}}={L(m)},\quad " if topic=="Normale" else "")
                + rf"y-{L(y)}=\left({L(m)}\right)(x-{c}),\quad y={L(line)},\quad \alpha=\arctan\left({L(m)}\right)\approx {float(s.deg(s.atan(m))):.2f}^\circ",
            )
        if topic == "Lineare Näherung":
            z = c + s.Rational(1, 10)
            q(
                f"Nähern Sie f({str(float(z)).replace('.', ',')}) mit der Tangente an.",
                2,
                "Gehe vom bekannten Funktionswert aus und addiere Steigung mal Schrittweite.",
                rf"T(x)={L(line)},\quad T({L(z)})={L(line.subs(X, z))}",
            )
        task.curve(
            "Sekante"
            if topic == "Mittlere Änderungsrate"
            else "Normale"
            if topic == "Normale"
            else "Tangente",
            line,
            c - 1,
            c + 1,
            solution=True,
        )
    elif topic == "Logarithmus ableiten":
        f = k * s.log(a * X + b)
        lo, hi = 0, 4
        q(
            "Bestimmen Sie Definitionsbereich und Ableitung.",
            3,
            "Das Argument des Logarithmus muss positiv sein. Dividiere die innere Ableitung durch das Argument und berücksichtige den Vorfaktor.",
            rf"x>{L(-b / a)},\quad f'(x)={L(s.diff(f, X))}",
        )
    elif topic in (
        "Produkt- und Kettenregel",
        "Trigonometrische Funktionen ableiten",
        "Ableitungsgraph",
    ):
        f = {
            "Produkt- und Kettenregel": X * s.exp(-a * X),
            "Trigonometrische Funktionen ableiten": b * s.sin(a * X) + k * s.cos(X),
            "Ableitungsgraph": a * X**3 - b * X,
        }[topic]
        lo, hi = (0, 3) if f.has(s.exp) else (-2, 2)
        q(
            "Bestimmen Sie f′ und erläutern Sie Ihren Ansatz.",
            3,
            {
                "Produkt- und Kettenregel": "Leite beim Produkt abwechselnd einen Faktor ab. Beim Exponentialterm multiplizierst du mit der inneren Ableitung.",
                "Trigonometrische Funktionen ableiten": "Sinus wird zu Kosinus, Kosinus zu negativem Sinus. Beachte den inneren Faktor.",
                "Ableitungsgraph": "Wende die Potenzregel an. Wo f fällt, liegt f′ unter der x-Achse.",
            }[topic],
            rf"f'(x)={L(s.diff(f, X))}",
        )
        if topic == "Ableitungsgraph":
            q(
                "Skizzieren Sie den Ableitungsgraphen und begründen Sie seine Nullstellen.",
                2,
                "Der Ableitungsgraph ist eine nach oben geöffnete Parabel. Seine Nullstellen entsprechen waagerechten Tangenten von f.",
                rf"x=\pm {L(s.sqrt(b / (3 * a)))}",
            )
        task.curve("f′", s.diff(f, X), lo, hi, solution=True)
    elif topic == "Funktionsgraph aus der Ableitung":
        deriv = 2 * a * (X - b)
        task.given = rf"f'(x)={L(deriv)},\quad f({b})={k}"
        q(
            "Rekonstruieren und skizzieren Sie den Funktionsgraphen. Begründen Sie die Lage seines Tiefpunkts.",
            4,
            "Eine Stammfunktion liefert die gesuchte Kurve bis auf eine Verschiebung. Der vorgegebene Funktionswert legt die Höhe fest. Die Steigung wechselt von negativ zu positiv.",
            rf"f(x)={L(f)},\quad T({b}\mid {k})",
        )
        task.curve("f′", deriv, lo, hi)
        task.curve("f", f, lo, hi, solution=True)
        return task
    elif topic == "Monotonie und Extrempunkte":
        q(
            "Bestimmen Sie den Extrempunkt und begründen Sie die Monotonie auf beiden Seiten.",
            4,
            f"Links von {b} ist die Ableitung negativ, rechts positiv. Der Graph fällt und steigt anschließend.",
            rf"f'(x)={L(s.diff(f, X))},\quad f''(x)={L(2 * a)}>0,\quad T({b}\mid {k})",
        )
    elif topic == "Krümmung und Wendepunkt":
        f = a * (X - b) ** 3 + k
        q(
            "Untersuchen Sie das Krümmungsverhalten und bestimmen Sie den Wendepunkt.",
            4,
            f"Die zweite Ableitung wechselt bei {b} von negativ (rechtsgekrümmt) zu positiv (linksgekrümmt).",
            rf"f''(x)={L(s.diff(f, X, 2))},\quad W({b}\mid {k})",
        )
    elif topic == "Newtonverfahren":
        d = b * b + a
        f = X**2 - d
        c = b + a + 1
        z = c - f.subs(X, c) / s.diff(f, X).subs(X, c)
        q(
            f"Berechnen Sie ausgehend von x₀ = {c} den ersten Newton-Schritt zur positiven Nullstelle.",
            3,
            "Die Tangente im Startpunkt schneidet die x-Achse beim nächsten Näherungswert.",
            rf"f({c})={c}^2-{d}={L(f.subs(X,c))},\quad f'({c})=2\cdot {c}={2*c},\quad x_1={c}-\frac{{{L(f.subs(X,c))}}}{{{2*c}}},\quad x_1={L(z)}",
        )
        z2 = z - f.subs(X,z) / s.diff(f,X).subs(X,z)
        q("Führen Sie einen zweiten Schritt aus. Beurteilen Sie die Verbesserung anhand der Residuen.", 3,
          "Setze den ersten Näherungswert in dieselbe Vorschrift ein. Der Betrag des Funktionswerts sinkt.",
          rf"x_2={L(z)}-\frac{{{L(f.subs(X,z))}}}{{{L(2*z)}}},\quad x_2={L(z2)},\quad |f(x_2)|\approx {float(abs(f.subs(X,z2))):.4g} < |f(x_1)|\approx {float(abs(f.subs(X,z))):.4g}")
        hi = max(hi,c+1)
        task.curve("Tangente", f.subs(X, c) + 2 * c * (X - c), 0, hi, solution=True)
    elif topic == "Funktionsschar und Ortskurve":
        t = s.Symbol("t", real=True)
        F = a * (X - t) ** 2 + b * t + k
        task.given = rf"f_t(x)={L(F)},\quad t\in\mathbb{{R}}"
        q(
            "Bestimmen Sie die Tiefpunkte der Schar und leiten Sie deren Ortskurve her.",
            4,
            "Die Ableitung verschwindet bei x=t. Ersetze in der Höhe des Tiefpunkts den Parameter durch seine x-Koordinate.",
            rf"f_t''={2 * a}>0,\quad T_t(t\mid {L(b * t + k)}),\quad y={L(b * X + k)}",
        )
        for i in (-1, 0, 1):
            task.curve(f"t = {i}", F.subs(t, i), -3, 3)
        task.curve("Ortskurve", b * X + k, -3, 3, solution=True)
        return task
    elif topic == "Funktion aus Bedingungen":
        task.given = rf"f(x)=u(x-{b})^2+v,\quad f({b})={k},\quad f({b + 1})={a + k}"
        q(
            "Ermitteln Sie die Funktionsgleichung aus den beiden Bedingungen.",
            3,
            "Die erste Bedingung bestimmt die Höhe des Scheitels. Die zweite bestimmt den Streckfaktor.",
            rf"v={k},\quad u+v={a + k},\quad f(x)={L(f)}",
        )
    elif topic == "Extremwert im Sachzusammenhang":
        h = a + b
        f = X * (2 * h - X)
        lo, hi = 0, 2 * h
        task.given = (
            rf"U={4 * h}\,\mathrm{{m}}\quad\text{{(Umfang eines rechteckigen Gartens)}}"
        )
        q(
            "Bestimmen und begründen Sie die Seitenlängen für die größte Fläche.",
            4,
            "Setze die Umfangsbedingung in das Produkt der Seitenlängen ein. Die Flächenparabel ist nach unten geöffnet.",
            rf"A(x)={L(f)},\quad A'(x)={L(s.diff(f, X))},\quad x=y={h}\,\mathrm{{m}},\quad A_{{max}}={h * h}\,\mathrm{{m}}^2",
        )
    else:
        return integral(topic, a, b, k)
    task.given = task.given or rf"f(x)={L(f)}"
    if topic in ("Mittlere Änderungsrate", "Momentane Änderungsrate"):
        task.given += r",\quad x\text{ in Minuten},\quad f(x)\text{ in Litern}"
        q(
            "Deuten Sie die berechnete Rate für den Flüssigkeitsbestand.",
            1,
            "Die Rate beschreibt den Zuwachs in Litern pro Minute, "
            + (
                "gemittelt über das angegebene Zeitintervall."
                if topic == "Mittlere Änderungsrate"
                else "zum betrachteten Zeitpunkt."
            ),
            rf"m={L(m)}\,\mathrm{{L/min}}",
        )
    task.curve(
        "Modell" if topic == "Extremwert im Sachzusammenhang" else "f",
        f,
        lo,
        hi,
        solution=topic
        in ("Funktion aus Bedingungen", "Extremwert im Sachzusammenhang"),
    )
    return task


def integral(topic, a, b, k):
    lo, hi = 0, b
    f = a * X + k
    task = Task(rf"f(x)={L(f)}")
    q = task.ask
    if topic in (
        "Stammfunktion nachweisen",
        "Logarithmische Stammfunktion",
        "Lineare Substitution",
    ):
        f = {
            "Stammfunktion nachweisen": f,
            "Logarithmische Stammfunktion": a / X,
            "Lineare Substitution": [(a*X+k)**3,s.exp(a*X+k),s.sin(a*X+k)][int(b)%3],
        }[topic]
        F = (
            s.integrate(f, X)
            if topic != "Lineare Substitution"
            else [(a*X+k)**4/(4*a),s.exp(a*X+k)/a,-s.cos(a*X+k)/a][int(b)%3]
        )
        task.given = rf"f(x)={L(f)}"
        if topic == "Logarithmische Stammfunktion":
            task.given += r",\quad x>0"
            lo = s.Rational(1, 2)
        if topic == "Stammfunktion nachweisen":
            task.given += rf",\quad F(x)={L(F + b)}"
            q(
                "Zeigen Sie, dass F eine Stammfunktion von f ist.",
                2,
                "Leite F ab. Die additive Konstante fällt weg.",
                rf"F'(x)={L(s.diff(F + b, X))}=f(x)",
            )
        else:
            q(
                "Bestimmen Sie alle Stammfunktionen und überprüfen Sie das Ergebnis.",
                3,
                "Die Ableitung von ln(x) ist 1/x."
                if f == a / X
                else "Substituiere den inneren linearen Term. Der Kehrwert seiner Steigung gleicht die innere Ableitung aus.",
                rf"F(x)={L(F)}+C,\quad F'(x)={L(s.diff(F, X))}",
            )
    elif topic == "Integralfunktion und Hauptsatz":
        G = s.integrate(f, X) - s.integrate(f, X).subs(X, 0)
        q(
            "Bestimmen Sie die Integralfunktion zur unteren Grenze null und begründen Sie den Zusammenhang mit f.",
            4,
            "Beim Verschieben der Obergrenze um eine kleine Breite wächst die Fläche ungefähr um Breite mal Funktionshöhe. Im Grenzwert folgt die Ableitung.",
            rf"I(x)=\int_0^x f(t)\,dt={L(G)},\quad I'(x)={L(s.diff(G, X))}",
        )
        task.curve("Integralfunktion", G, lo, hi, solution=True)
    elif topic == "Fläche zwischen Graphen":
        f = X * (b - X) + k
        task.given = rf"f(x)={L(f)},\quad g(x)={k}"
        task.visual = Area(X, f, k, (0,b))
        task.curve("g", k, lo, hi)
        q(
            "Berechnen Sie den eingeschlossenen Flächeninhalt.",
            4,
            f"Die Graphen schneiden sich bei 0 und {b}. Dazwischen liegt f oberhalb von g.",
            rf"A=\int_0^{{{b}}}({L(s.expand(f - k))})\,dx={L(s.integrate(f - k, (X, 0, b)))}",
        )
    elif topic == "Bestand aus Änderungsrate":
        task.given = rf"r(t)={L(f.subs(X, s.Symbol('t')))}\,\mathrm{{L/min}},\quad B(0)={b}\,\mathrm{{L}}"
        q(
            f"Berechnen Sie den Tankinhalt nach {hi} Minuten.",
            3,
            "Integriere die Zuflussrate über die Zeit und addiere die Anfangsmenge.",
            rf"B({hi})={b}+\int_0^{{{hi}}}r(t)\,dt={L(b + s.integrate(f, (X, 0, hi)))}\,\mathrm{{L}}",
        )
    elif topic == "Rotationsvolumen":
        q(
            f"Berechnen Sie das Volumen, wenn die Fläche zwischen Graph und x-Achse auf [0; {hi}] um die x-Achse rotiert.",
            4,
            "Ein Querschnitt ist eine Kreisscheibe mit dem Radius f(x). Integriere die Querschnittsfläche.",
            rf"V=\pi\int_0^{{{hi}}} f(x)^2\,dx={L(s.pi * s.integrate(f**2, (X, 0, hi)))}",
        )
    elif topic == "Bestimmtes Integral":
        zero = b*k/(k+2)
        f = a * (X - zero)
        task.visual = Area(X, f, 0, (0,zero,b))
        task.given = rf"f(x)={L(f)}"
        q(
            f"Berechnen und deuten Sie das bestimmte Integral auf [0; {hi}].",
            3,
            "Werte eine Stammfunktion an beiden Grenzen aus. Die Teilflächen unterhalb und oberhalb der Achse gehen mit entgegengesetzten Vorzeichen ein.",
            rf"F(x)={L(s.integrate(f, X))},\quad F({hi})-F(0)={L(s.integrate(f, (X, 0, hi)))}",
        )
    else:
        raise KeyError(topic)
    task.curve(
        "Zuflussrate" if topic == "Bestand aus Änderungsrate" else "f", f, lo, hi
    )
    return task


def statistics(topic, mode, seed):
    rng = Random(seed)
    aid = mode == AID
    unit = next(name for name, topics in PLAN["Stochastik"].items() if topic in topics)
    if unit == "Bedingte Wahrscheinlichkeit":
        a, b, c = [s.Integer(rng.randint(1, 8 if aid else 4)) for _ in range(3)]
        d = b * c / a if seed % 2 and (b * c) % a == 0 else s.Integer(rng.randint(1, 7))
        n = a + b + c + d
        task = Task(
            rf"\text{{Umfrage: A = Busnutzung, B = Bahnnutzung.}}\quad N={n},\quad n(A)={a + b},\quad n(B)={a + c},\quad n(A\cap B)={a}"
        )
        q = task.ask
        if topic == "Vierfeldertafel":
            q(
                "Erstellen Sie die Vierfeldertafel. Verwenden Sie A und sein Gegenereignis als Zeilen, B und sein Gegenereignis als Spalten.",
                3,
                "Ziehe das gemeinsame Feld von den jeweiligen Randsummen ab. Ergänze das letzte Feld über die Gesamtzahl.",
                rf"\begin{{array}}{{c|cc|c}} &B&\bar B&\Sigma\\ A&{a}&{b}&{a + b}\\ \bar A&{c}&{d}&{c + d}\\ \hline\Sigma&{a + c}&{b + d}&{n}\end{{array}}",
            )
        elif topic == "Vereinigung und Schnitt":
            q(
                "Berechnen Sie die Wahrscheinlichkeit für beide Ereignisse und für mindestens eines.",
                3,
                "Teile die gemeinsame Anzahl durch N. Beim Addieren der Randhäufigkeiten wird die Schnittmenge doppelt gezählt.",
                rf"P(A\cap B)={L(a / n)},\quad P(A\cup B)=\frac{{{a + b}+{a + c}-{a}}}{{{n}}}={L((a + b + c) / n)}",
            )
        elif topic == "Bedingte Wahrscheinlichkeit berechnen":
            q(
                "Berechnen Sie P(B|A) und P(A|B). Deuten Sie beide im Kontext der Umfrage.",
                3,
                "Beide Anteile zählen dieselben gemeinsamen Fälle. P(B|A) beschreibt den Bahnanteil unter den Busnutzenden. P(A|B) beschreibt den Busanteil unter den Bahnnutzenden.",
                rf"P(B\mid A)=\frac{{{a}}}{{{a + b}}}={L(a / (a + b))},\quad P(A\mid B)=\frac{{{a}}}{{{a + c}}}={L(a / (a + c))}",
            )
        else:
            joint, prod = a / n, (a + b) * (a + c) / n**2
            q(
                "Untersuchen Sie A und B auf stochastische Unabhängigkeit.",
                3,
                "Vergleiche die Schnittwahrscheinlichkeit mit dem Produkt der Randwahrscheinlichkeiten. Hier sind A und B "
                + ("unabhängig." if joint == prod else "abhängig."),
                rf"P(A\cap B)={L(joint)},\quad P(A)P(B)={L(prod)}",
            )
        for label, counts in [("B", [a, c]), ("Gegenereignis zu B", [b, d])]:
            task.figures.append(
                (True, go.Bar(name=label, x=[0, 1], y=list(map(int, counts))))
            )
        return task

    n = s.Integer(rng.randint(8, 12) if aid else rng.randint(4, 6))
    p = rng.choice([s.Rational(1, 4), s.Rational(1, 2), s.Rational(3, 4)])
    k = rng.randint(1, int(n) - 1)
    if unit == "Beurteilende Statistik":
        n = s.Integer(100 * rng.randint(1, 5 if aid else 2))
        h = s.Rational(rng.randint(25, 75), 100)
        measured = int(h * n)
        task = Task(
            rf"n={n},\quad k={measured}\ \text{{Treffer in einer Zufallsstichprobe}}"
        )
        q = task.ask
        if topic == "Repräsentative Stichprobe":
            task.given = rf"\text{{Eine Schule befragt ausschließlich die }}{n}\text{{ Mitglieder ihrer Sport-AGs.}}"
            q(
                "Beurteilen Sie, ob diese Auswahl den Sportanteil der gesamten Schule zuverlässig schätzen lässt. Schlagen Sie eine bessere Auswahl vor.",
                3,
                "Die Auswahl hängt bereits vom Sportinteresse ab. Ziehe zufällig aus allen Schülern, gegebenenfalls getrennt nach Jahrgang mit passenden Gewichten.",
                "",
            )
        elif topic == "Punktschätzung":
            q(
                "Schätzen Sie die unbekannte Trefferwahrscheinlichkeit und deuten Sie Ihren Schätzwert.",
                2,
                "Die relative Häufigkeit schätzt den Trefferanteil der Grundgesamtheit. Eine andere Stichprobe kann einen anderen Wert liefern.",
                rf"\hat p=\frac{{{measured}}}{{{n}}}={L(h)}={L(100 * h)}\,\%",
            )
        elif topic == "Stichproben simulieren":
            counts = np.random.default_rng(seed).binomial(int(n), float(p), size=30)
            task.given = rf"X\sim B({n},{L(p)}),\quad 30\ \text{{unabhängig simulierte Stichproben}}"
            task.figures.append(
                (
                    False,
                    go.Bar(
                        x=list(range(1, 31)),
                        y=counts.tolist(),
                        name="Trefferzahl je Stichprobe",
                    ),
                )
            )
            mean = s.Rational(int(sum(counts)), 30)
            q(
                "Vergleichen Sie den Mittelwert der simulierten Trefferzahlen mit dem theoretischen Erwartungswert und erklären Sie Abweichungen.",
                3,
                "Addiere die 30 Balkenhöhen und teile durch 30. Zufällige Stichproben schwanken um ihren Erwartungswert.",
                rf"\bar x={L(mean)},\quad E(X)=np={L(n * p)}",
            )
            q("Vergleichen Sie die Streuung der relativen Trefferhäufigkeit mit einer viermal so großen Stichprobe. Begründen Sie Ihre Erwartung für eine neue Simulation.",2,
              "Beim Übergang von der Trefferzahl zum Anteil dividierst du durch n. Daher sinkt dessen Standardabweichung beim Vervierfachen von n auf die Hälfte.",
              rf"\sigma_{{X/n}}={L(s.sqrt(p*(1-p)/n))},\quad \sigma_{{X'/(4n)}}={L(s.sqrt(p*(1-p)/(4*n)))}")
        else:
            known = topic == "Prognoseintervall"
            center = p if known else h
            level, z = rng.choice([(90, s.Rational(1645,1000)), (95, s.Rational(196,100)), (99, s.Rational(2576,1000))])
            radius = z * s.sqrt(center * (1 - center) / n)
            if known:
                task.given = rf"X\sim B({n},{L(p)}),\quad c={L(z.evalf(4))}"
            else:
                task.given += rf",\quad c={L(z.evalf(4))}"
            q(
                f"Bestimmen Sie ein näherungsweises {level}-%-Intervall für "
                + (
                    "die relative Trefferhäufigkeit einer neuen Stichprobe."
                    if known
                    else "die unbekannte Trefferwahrscheinlichkeit."
                ),
                4,
                "Beim Prognoseintervall ist p bekannt und die Stichprobe zufällig."
                if known
                else f"Beim Konfidenzintervall wird p aus der Stichprobe geschätzt. Bei wiederholter Anwendung überdecken ungefähr {level} % der so gewonnenen Intervalle das feste p.",
                rf"{L(center)}\pm {L(z.evalf(4))}\sqrt{{\frac{{{L(center)}(1-{L(center)})}}{{{n}}}}}\approx [{float(center - radius):.4f};\ {float(center + radius):.4f}]",
            )
            task.figures.append(
                (
                    True,
                    go.Scatter(
                        x=[
                            float(100 * (center - radius)),
                            float(100 * (center + radius)),
                        ],
                        y=[0, 0],
                        mode="lines+markers",
                        name="Intervall in %",
                    ),
                )
            )
        if topic == "Punktschätzung":
            task.figures.append(
                (
                    True,
                    go.Bar(
                        x=[1, 2],
                        y=[measured, int(n) - measured],
                        name="Treffer / übrige Fälle",
                    ),
                )
            )
        return task

    if topic in (
        "Normalverteilung und Parameter",
        "Intervallwahrscheinlichkeit",
        "Diskrete und stetige Zufallsgrößen",
    ):
        mu = s.Integer(rng.randint(47, 55))
        sigma = s.Integer(rng.randint(2, 6))
        task = Task(
            rf"\text{{Die Masse einer Packung in g sei }}Y\sim N({mu},{sigma**2})."
        )
        left, right = rng.randint(1, 3), rng.randint(1, 3)
        lo, hi = mu - left*sigma, mu + right*sigma
        density = (
            100 * s.exp(-((X - mu) ** 2) / (2 * sigma**2)) / (sigma * s.sqrt(2 * s.pi))
        )
        task.curve("Dichte (% pro g)", density, mu - 4 * sigma, mu + 4 * sigma)
        if topic == "Normalverteilung und Parameter":
            task.ask(
                "Bestimmen Sie Erwartungswert und Standardabweichung. Erläutern Sie die Symmetrie des Graphen.",
                3,
                "Der zweite Parameter ist die Varianz. Die Dichte hängt vom quadrierten Abstand zur Mitte ab.",
                rf"\mu={mu}\,\mathrm{{g}},\quad \sigma=\sqrt{{{sigma**2}}}={sigma}\,\mathrm{{g}}",
            )
        elif topic == "Diskrete und stetige Zufallsgrößen":
            task.ask(
                f"Vergleichen Sie das Wiegen einer Packung mit dem Zählen von Treffern bei {n} Versuchen. Begründen Sie, welche Einzelwerte positive Wahrscheinlichkeit haben können.",
                3,
                "Beim Zählen besitzt jeder mögliche Trefferwert eine Wahrscheinlichkeitsmasse. Bei einer stetigen Masse hat ein einzelner Wert keine Fläche unter der Dichte.",
                rf"X\in\{{0,\ldots,{n}\}},\quad P(Y={mu})=0",
            )
        else:
            task.visual = Normal(float(mu),float(sigma),float(lo),float(hi),"g")
            zl, zh = (lo - mu) / sigma, (hi - mu) / sigma
            prob = (s.erf(zh / s.sqrt(2)) - s.erf(zl / s.sqrt(2))) / 2
            task.ask(
                f"Berechnen Sie die Wahrscheinlichkeit für eine Masse zwischen {lo} g und {hi} g. Verwenden Sie Φ({zl}) ≈ {float((1+s.erf(zl/s.sqrt(2)))/2):.5f} und Φ({zh}) ≈ {float((1+s.erf(zh/s.sqrt(2)))/2):.5f}.",
                3,
                "Ziehe den Mittelwert von beiden Grenzen ab und teile durch die Standardabweichung. Subtrahiere die kumulierten Wahrscheinlichkeiten.",
                rf"P({lo}\le Y\le {hi})=\Phi({zh})-\Phi({zl})\approx {float(prob):.4f}",
            )
            task.curve("Gesuchtes Intervall", density, lo, hi, solution=True)
            task.figures[-1][1].fill = "tozeroy"
        return task
    masses = [s.binomial(n, j) * p**j * (1 - p) ** (n - j) for j in range(int(n) + 1)]
    task = Task(
        rf"\text{{Bei }}{n}\text{{ unabhängigen Würfen trifft eine Spielerin jeweils mit }}p={L(p)}."
    )
    task.figures.append(
        (
            topic != "Binomialverteilung am Graphen",
            go.Bar(
                x=list(range(int(n) + 1)),
                y=[float(100 * m) for m in masses],
                name="Wahrscheinlichkeit in %",
            ),
        )
    )
    if topic in ("Einzelwahrscheinlichkeit","Kumulierte Wahrscheinlichkeit"):
        task.visual = Binomial(int(n),float(p),k if topic=="Einzelwahrscheinlichkeit" else 0,k)
    if topic == "Bernoulli-Kette und Parameter":
        task.ask(
            "Definieren Sie eine passende Zufallsgröße und begründen Sie die Verteilung.",
            3,
            "Zähle Treffer. Jeder Wurf hat zwei mögliche Ergebnisse, die Trefferchance ist konstant und die Würfe sind unabhängig.",
            rf"X=\text{{Anzahl der Treffer}},\quad X\sim B({n},{L(p)})",
        )
    elif topic == "Einzelwahrscheinlichkeit":
        task.ask(
            f"Berechnen Sie die Wahrscheinlichkeit für genau {k} Treffer.",
            3,
            "Multipliziere die Wahrscheinlichkeit einer bestimmten Reihenfolge mit der Zahl möglicher Trefferanordnungen.",
            rf"P(X={k})=\binom{{{n}}}{{{k}}}({L(p)})^{{{k}}}(1-{L(p)})^{{{n - k}}}={L(masses[k])}",
        )
    elif topic == "Kumulierte Wahrscheinlichkeit":
        task.ask(
            f"Berechnen Sie die Wahrscheinlichkeit für höchstens {k} Treffer.",
            3,
            "Addiere die Einzelwahrscheinlichkeiten ab null bis einschließlich der genannten Grenze.",
            rf"P(X\le {k})=\sum_{{j=0}}^{{{k}}}\binom{{{n}}}j({L(p)})^j(1-{L(p)})^{{{n}-j}}={L(sum(masses[: k + 1]))}",
        )
    elif topic == "Binomialverteilung am Graphen":
        task.given = r"X\sim B(n,p)\quad\text{(Balkenhöhen in Prozent)}"
        task.ask(
            "Ermitteln Sie n und p aus den Balken. Nutzen Sie bei kleinen Balken die Werte beim Überfahren.",
            4,
            "Der größte mögliche Trefferwert ist n. Der gewichtete Mittelwert der Balken ist np. Alternativ liefert der Balken bei null die Gleichung (1−p)ⁿ=P(X=0).",
            rf"n={n},\quad E(X)={L(n * p)},\quad p=E(X)/n={L(p)}",
        )
    elif topic == "Binomialverteilung skizzieren":
        center = n * p
        maximum = max(masses)
        modes = [str(j) for j, m in enumerate(masses) if m == maximum]
        shape = (
            "symmetrisch"
            if p == s.Rational(1, 2)
            else "rechtsschief"
            if p < s.Rational(1, 2)
            else "linksschief"
        )
        task.ask(
            "Skizzieren Sie das Histogramm. Begründen Sie die Lage des Schwerpunkts und beschreiben Sie die Form.",
            4,
            "Trage zu jeder Trefferzahl einen Balken mit der entsprechenden Einzelwahrscheinlichkeit ein. Die Verteilung ist "
            + shape
            + ". Die höchste Säule liegt bei "
            + ", ".join(modes)
            + ".",
            rf"P(X=j)=\binom{{{n}}}j({L(p)})^j(1-{L(p)})^{{{n}-j}},\quad \mu={L(center)}",
        )
    else:
        task.ask(
            "Berechnen und deuten Sie Erwartungswert und Standardabweichung der Trefferzahl.",
            3,
            "Der Erwartungswert ist der langfristige Durchschnitt. Die Standardabweichung beschreibt die Streuung in Treffern.",
            rf"\mu=np={L(n * p)},\quad \sigma=\sqrt{{np(1-p)}}={L(s.sqrt(n * p * (1 - p)))}",
        )
    return task
