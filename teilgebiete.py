"""Gezielte Aufgaben für einzelne Blätter der Themenstruktur."""

from lernplots import Area, Lot
from random import Random
import sympy as s
from geometry import AID
from oberstufe import X, L, Task


def build(number, mode, seed):
    rng = Random(seed)
    a, b, k = [s.Integer(rng.randint(1, 7 if mode == AID else 4)) for _ in range(3)]
    task = Task("")
    q = task.ask
    if number.startswith("1.1"):
        f = a + b / (1 + X**2)
        task.given = rf"f(x)={L(f)}"
        if number == "1.1.1":
            pts = [-100, -10, 0, 10, 100]
            task.given = (
                r"\begin{array}{c|rrrrr}x&"
                + "&".join(map(str, pts))
                + r"\\ f(x)&"
                + "&".join(f"{float(f.subs(X, i)):.4f}" for i in pts)
                + r"\end{array}"
            )
            task.curve("f", f, -10, 10)
            task.horizontal_asymptote(a,-10,10)
            q(
                "Vermuten Sie anhand der gerundeten Tabellenwerte und des Graphen beide Grenzwerte. Beschreiben Sie die Annäherung.",
                3,
                "Beide Äste nähern sich derselben Höhe von oben. Endlich viele Messwerte stützen eine Vermutung.",
                rf"\lim_{{x\to\pm\infty}}f(x)={a}",
            )
        elif number == "1.1.7":
            jump = rng.choice([0, k])
            task.given = rf"f(x)=\begin{{cases}}{L(a * X)}&x<{b}\\{L(a * X + jump)}&x\ge {b}\end{{cases}}"
            q(
                f"Untersuchen Sie die Stetigkeit bei x = {b}. Vergleichen Sie beide einseitigen Grenzwerte mit dem Funktionswert.",
                3,
                "Alle drei Werte müssen übereinstimmen. Hier ist die Funktion "
                + ("stetig." if jump == 0 else "unstetig."),
                rf"L_-={a * b},\quad L_+=f({b})={a * b + jump}",
            )
        else:
            f = a * X ** (2 if seed % 2 else 3) - b
            task.given = rf"f(x)={L(f)},\quad x_0={k}"
            q(
                "Geben Sie die Grenzwerte für beide unendlichen Richtungen und bei x₀ in Grenzwertschreibweise an. Begründen Sie mit den Grenzwertsätzen.",
                3,
                "Im Unendlichen dominiert der höchste Potenzterm. An der endlichen Stelle gelten Potenz-, Faktor- und Summenregel für Grenzwerte.",
                rf"\lim_{{x\to-\infty}}f(x)={L(s.limit(f, X, -s.oo))},\quad\lim_{{x\to\infty}}f(x)=\infty,\quad\lim_{{x\to {k}}}f(x)={L(f.subs(X, k))}",
            )
    elif number == "1.2.2":
        h = s.Symbol("h", real=True)
        f = a * X**2 + k * X
        quotient = s.cancel((f.subs(X, b + h) - f.subs(X, b)) / h)
        task.given = rf"f(x)={L(f)},\quad x_0={b}"
        q(
            "Bestimmen Sie die momentane Änderungsrate als Grenzwert der Sekantensteigungen. Deuten Sie das Ergebnis geometrisch.",
            4,
            "Setze x₀+h und x₀ ein. Nach dem Subtrahieren lässt sich h für h ungleich null kürzen. Im Grenzübergang wird die Sekantensteigung zur Tangentensteigung.",
            rf"\frac{{f({b}+h)-f({b})}}h={L(quotient)},\quad f'({b})=\lim_{{h\to0}}({L(quotient)})={L(s.limit(quotient, h, 0))}",
        )
        task.curve("f", f, b - 2, b + 2)
        task.curve(
            "Tangente",
            f.subs(X, b) + quotient.subs(h, 0) * (X - b),
            b - 2,
            b + 2,
            solution=True,
        )
    elif number == "1.2.3":
        f = a * s.Abs(X - b)
        task.given = rf"f(x)={L(f)}"
        q(
            f"Zeigen Sie mit den einseitigen Steigungen, ob f bei {b} differenzierbar ist.",
            3,
            "Die beiden Geradenstücke treffen sich an einem Knick. Die einseitigen Steigungen unterscheiden sich.",
            rf"m_-={-a},\quad m_+={a}",
        )
        task.curve("f", f, b - 3, b + 3)
    elif number.startswith("1.3") or number == "1.2.7":
        f, rule = {
            "1.2.7": (a * X**2 + b, "Potenzregel"),
            "1.3.1": (a + b, "Konstantenregel"),
            "1.3.2": (X ** (b + 1), "Potenzregel"),
            "1.3.3": (X ** (b + 1) + a * X, "Summenregel"),
            "1.3.4": (a * X ** (b + 1), "Faktorregel"),
            "1.3.5": ((X + b) * s.exp(a * X), "Produktregel"),
            "1.3.6": ((a * X + b) ** (k + 1), "Kettenregel"),
            "1.3.7": (a * s.sin(X) + b * s.cos(X), "Ableitungen von Sinus und Kosinus"),
            "1.3.8": (s.exp(a * X + b), "Kettenregel für die Exponentialfunktion"),
        }[number]
        task.given = rf"f(x)={L(f)}"
        q(
            "Bilden Sie die Ableitungsfunktion und deuten Sie ihren Wert an der Stelle null.",
            3,
            f"Wende die {rule} an. Der Wert bei null gibt dort die Tangentensteigung an.",
            rf"f'(x)={L(s.diff(f, X))},\quad f'(0)={L(s.diff(f, X).subs(X, 0))}",
        )
    elif number.startswith("1.4"):
        f = a * (X - b) ** 3 - 3 * a * (X - b) + k
        d = s.diff(f, X)
        task.given = rf"f(x)={L(f)},\quad {b - 2}\le x\le {b + 2}"
        if number in ("1.4.10", "1.4.11"):
            reverse = seed % 2 == 0
            task.given = (
                rf"f({b})={k}" if reverse else r"\text{Gegeben ist der Graph von }f."
            )
            task.curve("f′" if reverse else "f", d if reverse else f, b - 2, b + 2)
            task.curve(
                "f" if reverse else "f′",
                f if reverse else d,
                b - 2,
                b + 2,
                solution=True,
            )
            q(
                "Skizzieren Sie den Funktionsgraphen durch den angegebenen Punkt."
                if reverse
                else "Skizzieren Sie den Ableitungsgraphen.",
                4,
                "Die Funktion steigt außerhalb der beiden Extremstellen und fällt dazwischen. Die Ableitung wechselt dort ihr Vorzeichen und hat am Wendepunkt ein Minimum.",
                rf"H({b - 1}|{k + 2 * a}),\quad T({b + 1}|{k - 2 * a}),\quad W({b}|{k})"
                if reverse else rf"f'({b-1})=0,\quad f'({b+1})=0,\quad S_{{f'}}=({b},{-3*a}),\quad f'(x)<0\ \text{{für }}{b-1}<x<{b+1}",
            )
        elif number == "1.4.9":
            m = d.subs(X, b)
            q(
                f"Bestimmen Sie bei x = {b} beide Anstiegswinkel im Bereich (−90°, 90°).",
                3,
                "Bilde den Arkustangens der Steigungen. Die Normale hat die negativ reziproke Steigung.",
                rf"m_T={m},\quad \alpha_T\approx {float(s.deg(s.atan(m))):.2f}^\circ,\quad \alpha_N\approx {float(s.deg(s.atan(-1 / m))):.2f}^\circ",
            )
        else:
            q(
                "Untersuchen Sie die inneren Extrem- und Wendestellen. Begründen Sie die Klassifikation mit Ableitungen und skizzieren Sie den Verlauf.",
                5,
                "Setze die erste bzw. zweite Ableitung null. Die zweite Ableitung ist am ersten Extrempunkt negativ, am zweiten positiv. Am Wendepunkt wechselt die Krümmung.",
                rf"f'={L(s.factor(d))},\quad f''={L(s.diff(d, X))},\quad H({b - 1}|{k + 2 * a}),\ T({b + 1}|{k - 2 * a}),\ W({b}|{k})",
            )
            q(
                "Ermitteln Sie die globalen Extremwerte auf dem angegebenen Intervall.",
                2,
                "Vergleiche Hoch- und Tiefpunkt mit beiden Randwerten. Jeder Extremwert wird auch an einem Rand erreicht.",
                rf"\min f=f({b - 2})=f({b + 1})={k - 2 * a},\quad \max f=f({b + 2})=f({b - 1})={k + 2 * a}",
            )
            task.curve("f", f, b - 2, b + 2, solution=True)
    elif number.startswith("1.6"):
        rate = a * (X - b)
        end = b + k
        F = s.integrate(rate, X)
        delta = F.subs(X, end) - F.subs(X, 0)
        total = a * (b * b + k * k) / 2
        task.given = rf"f(x)={L(rate)},\quad x\in[0;{end}]"
        if number in ("1.6.2", "1.6.3"):
            q(
                "Bestimmen Sie alle Stammfunktionen und überprüfen Sie das Ergebnis durch Ableiten.",
                3,
                "Integriere die Summanden einzeln. Jede additive Konstante verschwindet beim Ableiten.",
                rf"F(x)={L(F)}+C,\quad C\in\mathbb R,\quad F'(x)={L(rate.expand())}",
            )
        elif number == "1.6.9":
            q(
                "Begründen Sie geometrisch, warum die Ableitung der Flächenbilanz A(x) mit unterer Grenze null gleich f(x) ist. Leiten Sie die Auswertungsformel her.",
                4,
                "Der zusätzliche schmale Streifen hat hier die mittlere Höhe seiner beiden Randwerte. Für h gegen null geht diese Höhe gegen f(x). Daher unterscheiden sich A und jede Stammfunktion nur um eine Konstante.",
                r"\frac{A(x+h)-A(x)}h=\frac{f(x)+f(x+h)}2\to f(x),\quad A(v)-A(u)=F(v)-F(u)",
            )
        else:
            velocity = number == "1.6.14"
            stock = number in ("1.6.7", "1.6.16")
            initial = a * b * b + k
            if velocity or stock:
                symbol = "r" if stock else "v"
                unit = "L/min" if stock else "m/s"
                task.given = rf"{symbol}(t)={L(rate.subs(X, s.Symbol('t')))}\,\mathrm{{{unit}}},\quad 0\le t\le {end}"
                if stock:
                    task.given += rf",\quad B(0)={initial}\,\mathrm{{L}}"
            q(
                "Berechnen Sie den kleinsten und den abschließenden Tankinhalt."
                if stock
                else "Berechnen Sie Ortsänderung und zurückgelegten Weg."
                if velocity
                else "Notieren und berechnen Sie das orientierte Integral und den gesamten Flächeninhalt.",
                4,
                "Bis zur Nullstelle ist die Rate negativ, danach positiv. Für die Bilanz addierst du mit Vorzeichen, für den Weg bzw. Flächeninhalt die Beträge. Bei einem Bestand addierst du die Bilanz zum Anfangswert.",
                rf"B({b})={L(initial - a * b * b / 2)}\,\mathrm L,\quad B({end})={L(initial + delta)}\,\mathrm L"
                if stock
                else rf"\int_0^{{{end}}}{L(rate)}\,dx={L(delta)},\qquad\int_0^{{{end}}}|{L(rate)}|\,dx={L(total)}",
            )
            if not (stock or velocity):
                task.visual = Area(X, rate, 0, (0,b,end))
            task.curve("Rate" if stock or velocity else "f", rate, 0, end)
    elif number.startswith("2."):
        task = geometry_task(number, a, b, k)
    else:
        task = probability_task(number, a, b, k, seed)
    return task


def geometry_task(number, a, b, k):
    plane = rf"x+{a}y={b}"
    task = Task(rf"E:\ {plane},\quad g(t)=(0,0,{k})+t(1,0,0)")
    q = task.ask
    if number in ("2.1.1", "2.1.4", "2.1.5"):
        task.given = rf"E:\ \vec x=(0,{b},{k})+u(1,{a},0)+v(0,0,1)"
        q(
            "Geben Sie Stütz- und Spannvektoren an und bestimmen Sie einen Normalenvektor. Stellen Sie Normalen- und Koordinatenform auf.",
            4,
            "Die Spannvektoren sind Richtungsvektoren in der Ebene. Ihr Kreuzprodukt ist orthogonal zu beiden. Setze den Stützpunkt in die Normalengleichung ein.",
            rf"\vec p=(0,{b},{k}),\quad \vec u=(1,{a},0),\quad \vec v=(0,0,1),\quad \vec n=({a},-1,0),\quad \vec n\cdot(\vec x-\vec p)=0,\quad {a}x-y={-b}",
        )
    elif number == "2.2.5":
        task.given = rf"E:\ {plane},\quad F:\ z={k}"
        q(
            "Bestimmen Sie die Schnittgerade.",
            3,
            "Setze y als freien Parameter und löse die erste Gleichung nach x auf. Die Höhe ist durch die zweite Ebene festgelegt.",
            rf"\vec x=({b},0,{k})+t({-a},1,0)",
        )
    elif number == "2.2.4":
        q(
            "Berechnen Sie den Durchstoßpunkt der Geraden durch die Ebene.",
            3,
            "Auf der Geraden gilt y=0 und x=t. Einsetzen liefert genau einen Parameter.",
            rf"t={b},\quad S=({b},0,{k})",
        )
    elif number == "2.3.5":
        task.visual = Lot((a,b,k),(0,0,0),(1,0,0))
        task.given = rf"P=({a},{b},{k}),\quad g(t)=(t,0,0)"
        q(
            "Notieren Sie den Abstand in mathematischer Schreibweise und bestimmen Sie ihn.",
            2,
            "Der Lotfuß auf der x-Achse besitzt dieselbe x-Koordinate wie P. Die beiden übrigen Komponenten liefern die Länge des Lots.",
            rf"F=({a},0,0),\quad \overrightarrow{{FP}}=({a}-{a},{b}-0,{k}-0),\quad d(P,g)=\sqrt{{{b}^2+{k}^2}}={L(s.sqrt(b * b + k * k))}",
        )
    elif int(a + b + k) % 3 == 1:
        task.given = rf"\text{{Bewässerungsfläche: }}(x-{a})^2+(y-{b})^2\le {(k + 1) ** 2},\quad \text{{Weg: }}y={b + 1}\quad (\mathrm m)"
        half = s.sqrt((k + 1) ** 2 - 1)
        q(
            "Bestimmen Sie die Länge des bewässerten Wegstücks. Begründen Sie die Wahl Ihres Modells.",
            4,
            "Der Weg schneidet die Kreisscheibe in einer Sehne. Setze die konstante Höhe in die Randgleichung ein und bilde die Differenz der x-Werte.",
            rf"x_{{1,2}}={a}\pm {L(half)},\quad l={L(2 * half)}\,\mathrm m",
        )
    elif int(a + b + k) % 3 == 2:
        task.given = rf"\text{{Flugroute }}P(t)=(0,0,{k})+t(1,1,1),\quad t\ge 0,\quad \text{{Kontrollfläche }}x+y={2 * b}"
        q(
            "Entscheiden Sie, ob und wo die Flugroute die unbegrenzte Kontrollfläche durchquert. Begründen Sie Ihren Ansatz.",
            3,
            "Setze die Bahnkoordinaten in die Ebenengleichung ein. Der positive Zeitparameter gehört zur Flugroute.",
            rf"t+t={2*b},\quad 2t={2 * b},\quad \frac{{2t}}{{2}}=\frac{{{2*b}}}{{2}},\quad t={b},\quad S=({b},{b},{k + b})",
        )
    else:
        task.given = rf"P=({a},{b},{k}),\quad \text{{Kabelverlauf }}K(t)=(t,0,0),\quad t\in\mathbb R\quad(\mathrm m)"
        q(
            "Ein Sensor soll das Kabel vom Standort P aus über die kürzeste Verbindung erreichen. Wählen und begründen Sie ein Verfahren. Wo endet die Verbindung und wie lang ist sie?",
            4,
            "Modelliere den Sensor als Punkt und das Kabel als Gerade. Der Lotfuß minimiert die Entfernung, denn jedes andere Kabelstück liefert eine zusätzliche Differenz in x-Richtung.",
            rf"F=({a},0,0),\quad d(P,K)={L(s.sqrt(b * b + k * k))}\,\mathrm m",
        )
    return task


def probability_task(number, a, b, k, seed):
    n = 2 * (a + b + k)
    p = s.Rational(1, 2)
    task = Task(rf"X\sim B({n},\tfrac12)")
    q = task.ask
    if number.startswith("3.1"):
        overlap = 0 if seed % 2 == 0 else k
        size = a + b + overlap + k
        task.given = rf"N={size},\quad n(A)={a + overlap},\quad n(B)={b + overlap},\quad n(A\cap B)={overlap}"
        if number == "3.1.3":
            q(
                "Zeichnen Sie ein Baumdiagramm mit A in der ersten Stufe und B in der zweiten. Beschriften Sie auch die Gegenäste.",
                4,
                "Die erste Stufe verwendet die Gesamtzahl. In der zweiten wird durch die jeweilige Gruppengröße geteilt. Die Gegenäste ergänzen jeweils auf eins.",
                rf"P(A)=\frac{{{a+overlap}}}{{{size}}},\quad P(\bar A)=\frac{{{b+k}}}{{{size}}},\quad "
                rf"P(B|A)=\frac{{{overlap}}}{{{a+overlap}}},\quad P(\bar B|A)=\frac{{{a}}}{{{a+overlap}}},\quad "
                rf"P(B|\bar A)=\frac{{{b}}}{{{b+k}}},\quad P(\bar B|\bar A)=\frac{{{k}}}{{{b+k}}}",
            )
        else:
            q(
                "Prüfen Sie, ob A und B unvereinbar sind. Berechnen Sie die Wahrscheinlichkeiten für Schnitt, Vereinigung und A ohne B.",
                3,
                "Unvereinbarkeit bedeutet eine leere Schnittmenge. Bei der Vereinigung zählen gemeinsame Fälle nur einmal. Für A ohne B entfernst du diese Fälle aus A. Hier sind A und B "
                + ("unvereinbar." if overlap == 0 else "vereinbar."),
                rf"P(A\cap B)={L(overlap / size)},\quad P(A\cup B)={L((a + b + overlap) / size)},\quad P(A\setminus B)={L(a / size)}",
            )
    elif number == "3.2.2":
        task.given = rf"\text{{Im Beutel liegen }}{a}\text{{ rote und }}{b}\text{{ blaue Kugeln.}}"
        q(
            "Zweimal mit Zurücklegen ziehen. Stellen Sie die Verteilung der Anzahl roter Kugeln auf und prüfen Sie die Summe.",
            3,
            "Beide Züge sind unabhängig. Für genau einen roten Treffer gibt es zwei mögliche Reihenfolgen.",
            rf"p_0={L((b / (a + b)) ** 2)},\quad p_1={L(2 * a * b / (a + b) ** 2)},\quad p_2={L((a / (a + b)) ** 2)},\quad \sum p_i=1",
        )
    elif number.startswith("3.3"):
        if number == "3.3.2":
            q(
                f"Wie viele Anordnungen mit genau {k} Treffern gibt es? Begründen Sie Ihren Ansatz.",
                2,
                "Wähle die Trefferplätze aus allen Versuchspositionen. Die Reihenfolge der ausgewählten Plätze ist unerheblich.",
                rf"\binom{{{n}}}{{{k}}}={s.binomial(n, k)}",
            )
        elif number == "3.3.10":
            m = 1 + seed % 3
            rad = m * s.sqrt(n * p * (1 - p))
            q(
                f"Bestimmen Sie den Radius der {m}-Sigma-Umgebung und alle darin enthaltenen Trefferzahlen.",
                3,
                "Multipliziere die Standardabweichung mit dem angegebenen Faktor. Runde die untere Grenze nach oben und die obere nach unten und beachte den Wertebereich.",
                rf"r={L(rad)},\quad {max(0, s.ceiling(n * p - rad))}\le X\le {min(n, s.floor(n * p + rad))}",
            )
        else:
            task.given = rf"\text{{Bei }}{n}\text{{ unabhängigen Würfen trifft eine Spielerin mit }}p=\tfrac12."
            q(
                f"Übersetzen Sie „mindestens {k}, aber weniger als {k + 3} Treffer“ in ein Ereignis und berechnen Sie dessen Wahrscheinlichkeit.",
                4,
                "Die obere Grenze ist ausgeschlossen. Addiere die Binomialwahrscheinlichkeiten für die drei zulässigen Trefferzahlen.",
                rf"P({k}\le X<{k + 3})=\sum_{{j={k}}}^{{{k + 2}}}\binom{{{n}}}j2^{{-{n}}}={L(sum(s.binomial(n, j) for j in range(k, k + 3)) / 2**n)}",
            )
    elif number.startswith("3.4"):
        mu, sd = 50 + a, b
        task.given = rf"\text{{Füllmasse in g: symmetrische Glockenform, Mittelwert }}{mu},\quad \text{{Standardabweichung }}{sd}."
        q(
            "Wählen und begründen Sie ein Modell für die Füllmasse. Geben Sie seine Dichte an. Wie würden Sie dagegen die Anzahl unterfüllter Packungen in einer unabhängigen Stichprobe mit konstanter Fehlerchance modellieren?",
            4,
            "Für die stetigen, annähernd glockenförmigen Massen eignet sich näherungsweise ein Normalmodell. Die Anzahl zählt unabhängige Ja-Nein-Ergebnisse und ist binomialverteilt.",
            rf"Y\sim N({mu},{sd**2}),\quad f(y)=\frac1{{{sd}\sqrt{{2\pi}}}}e^{{-(y-{mu})^2/{2 * sd**2}}},\quad X\sim B(n,p)",
        )
        task.curve(
            "Dichte",
            s.exp(-((X - mu) ** 2) / (2 * sd**2)) / (sd * s.sqrt(2 * s.pi)),
            mu - 4 * sd,
            mu + 4 * sd,
            solution=True,
        )
    else:
        n = 100 * a
        h = s.Rational(40 + k, 100)
        task.given = rf"n={n},\quad k={int(h * n)}\ \text{{Treffer in einer Zufallsstichprobe}},\quad z_{{90\%}}=1.645,\ z_{{99\%}}=2.576"
        err = s.sqrt(h * (1 - h) / n)
        q(
            "Erläutern Sie, welche Aussage über die Grundgesamtheit gesucht ist. Vergleichen Sie näherungsweise 90-%- und 99-%-Konfidenzintervalle. Was ändert sich bei vierfacher Stichprobengröße und gleichem Trefferanteil?",
            5,
            "Schätze den unbekannten Anteil mit der relativen Häufigkeit. Eine größere Sicherheitswahrscheinlichkeit vergrößert den Radius. Vierfaches n halbiert ihn. Bei wiederholten Zufallsstichproben überdeckt der entsprechende Anteil der Intervalle den wahren Parameter näherungsweise.",
            rf"\hat p={L(h)},\quad I_{{90}}=[{float(h - 1.645 * err):.3f};{float(h + 1.645 * err):.3f}],\quad I_{{99}}=[{float(h - 2.576 * err):.3f};{float(h + 2.576 * err):.3f}]",
        )
    return task
