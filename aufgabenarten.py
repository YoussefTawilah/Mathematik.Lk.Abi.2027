"""Direkte, inverse und prüfende Aufgaben zu einem gemeinsamen Modell je Thema."""

from random import Random
from rechenwege import isolate, substituted, setup_rows

import sympy as sp
import plotly.graph_objects as go
from mixplots import model_preview

from geometry import AID
from raummodelle import RaumModell
from oberstufe import Task, X
from lernplots import Area, Lot, Normal, Binomial

ARTEN = ("Berechnen", "Rückwärts bestimmen", "Aussage prüfen")
MIX = "Aufgabenarten im Wechsel"


def next_variant(seed):
    from transfer import new_seed

    return 3 * new_seed() + (seed + 1) % 3


def build(unit, mode, seed):
    rng = Random(seed)
    a, b = [sp.Integer(rng.randint(2, 8 if mode == AID else 4)) for _ in range(2)]
    kind = seed % 3
    if unit == "1.13":
        return tangent(a, b, kind, rng)
    if kind == 2 and unit in ("2.9", "3.3", "1.23"):
        return check_reasoning(unit, a, b, rng)
    models = (
        analysis_models
        if unit.startswith("1.")
        else geometry_models
        if unit.startswith("2.")
        else probability_models
    )
    given, parameter, output, expr, domain, method, inverse = models(unit, a, b)
    t = sp.Symbol("t", positive=True)
    value = sp.simplify(expr.subs(t, a))
    L = sp.latex
    task = Task(given)
    candidate = None
    if kind == 0:
        task.given += rf",\quad t={a}"
        task.ask(
            f"Bestimmen Sie {output}. Begründen Sie Ihren Ansatz.",
            3,
            method,
            "\n".join([rf"y(t)={L(expr)}", rf"y({a})={substituted(expr,t,a)}", rf"y({a})={L(value)}"]),
        )
    elif kind == 1:
        task.given += rf",\quad y={L(value)}"
        task.ask(
            f"Für {output} wurde der Wert y angegeben. Bestimmen Sie {parameter} t. {domain}",
            4,
            method + " " + inverse,
            "\n".join(isolate(expr, t, value)),
        )
    else:
        candidate = a if rng.choice([False, True]) else a + 1
        check = sp.simplify(expr.subs(t, candidate))
        task.given += rf",\quad y={L(value)}"
        task.ask(
            f"Eine Schülerin hält t = {candidate} für möglich. Prüfen Sie, ob das mit dem angegebenen Wert y für {output} vereinbar ist. Begründen Sie.",
            3,
            method
            + " "
            + (
                "Die Behauptung stimmt."
                if check == value
                else "Die Behauptung widerspricht dem gegebenen Wert."
            ),
            rf"y(t)={L(expr)}" + "\n" + rf"y({candidate})={substituted(expr,t,candidate)}" + "\n" + rf"y({candidate})={L(check)}"
            + (r"=" if check == value else r"\ne")
            + rf"{L(value)}",
        )
    prompt, marks, why, calculation = task.parts[0]
    task.parts[0] = (prompt, marks, why, setup_rows(unit, b) + "\n" + calculation)
    if kind == 0 and unit in ("1.15", "2.5", "3.5") and rng.randrange(2) == 0:
        from perspektivwechsel import wechsel
        wechsel(task, unit, a, b, rng.choice([0, 1]))
    if unit.startswith("2."):
        task.visual = RaumModell(unit,int(a),int(b),kind,int(candidate) if candidate is not None else None)
        return task
    if unit == "1.1":
        task.horizontal_asymptote(a/b,-8,8)
    elif unit == "1.23":
        task.visual = Area(X, a*X, 0, (0,b))
    elif unit in ("3.5","3.6"):
        task.visual = Binomial(2,float(a/(20*b)),2 if unit=="3.5" else 1,2)
    elif unit == "3.9":
        task.visual = Normal(float(b),float(a),float(b),float(b+2))
    model_preview(task, unit, kind, a, b, candidate, expr, 8 if mode == AID else 4)
    task.visual_after_solution = kind!=0
    return task


def check_reasoning(unit, a, b, rng):
    if unit == "2.9":
        shift = rng.choice([0, b])
        task = Task(rf"P=({a},{b},1),\quad g(s)=(s,0,0),\quad F=({a + shift},0,0)")
        task.visual = Lot((a,b,1),(0,0,0),(1,0,0),float(a+shift))
        task.ask(
            "Beurteilen Sie die Behauptung, F sei der nächste Geradenpunkt zu P. Begründen Sie geometrisch.",
            3,
            "F liegt auf g. Prüfe zusätzlich, ob PF senkrecht zur Richtung der Geraden steht. "
            + (
                "Das Skalarprodukt ist null, also ist F der Lotfuß."
                if shift == 0
                else "Das Skalarprodukt ist ungleich null. F ist kein Lotfuß."
            ),
            rf"F-P=({a+shift}-{a},0-{b},0-1),\quad F-P=({shift},-{b},-1),\quad (F-P)\cdot(1,0,0)={shift}\cdot1+(-{b})\cdot0+(-1)\cdot0={shift}",
        )
    elif unit == "3.3":
        both = a
        only_a = b
        only_b = rng.choice([b, b + 1])
        task = Task(
            rf"n(A\cap B)={both},\quad n(A)={both + only_a},\quad n(B)={both + only_b}"
        )
        task.figures.append((False,go.Bar(x=[1,2],y=[int(both+only_a),int(both+only_b)],
                                         name="Größe der Bezugsgruppe",text=["A","B"])))
        task.axis_titles=("Gruppe (1 = A, 2 = B)","Anzahl")
        task.ask(
            "Beurteilen Sie die Aussage, dass man hier die Bedingung vertauschen darf, ohne den Zahlenwert zu ändern.",
            3,
            "Bei beiden Anteilen zählen dieselben gemeinsamen Fälle. Die Nenner sind die jeweiligen Gruppengrößen. "
            + (
                "Hier stimmen sie überein."
                if only_a == only_b
                else "Hier unterscheiden sie sich."
            ),
            rf"P(A\mid B)=\frac{{{both}}}{{{both+only_b}}}={sp.latex(both / (both + only_b))},\quad P(B\mid A)=\frac{{{both}}}{{{both+only_a}}}={sp.latex(both / (both + only_a))}",
        )
    else:
        task = Task(rf"f(x)={a}x,\quad x\in[-{b},{b}]")
        task.ask(
            "Prüfen Sie die Behauptung, das Integral auf diesem Intervall gebe unmittelbar den geometrischen Flächeninhalt an.",
            3,
            "Die beiden gleich großen Dreiecke haben entgegengesetzte Vorzeichen in der Bilanz. Beim Flächeninhalt werden ihre Beträge addiert.",
            rf"\int_{{-{b}}}^{{{b}}}f(x)\,dx=0,\quad A=2\cdot\tfrac12\cdot{b}\cdot{a * b}={a * b * b}",
        )
        task.visual = Area(X,a*X,0,(-b,0,b))
        task.curve("f", a * X, -b, b)
    return task


def tangent(a, b, kind, rng):
    f = X**2 + b
    m = sp.diff(f, X).subs(X, a)
    y = f.subs(X, a)
    line = sp.expand(y + m * (X - a))
    task = Task(rf"f(x)={sp.latex(f)}")
    if kind == 0:
        task.ask(
            f"Bestimmen Sie die Tangente bei x = {a}.",
            3,
            "Berechne Punkthöhe und Steigung. Setze beides in die Punkt-Steigungs-Form ein.",
            rf"f'(x)=2x,\quad f'({a})=2\cdot {a}={m},\quad f({a})={a}^2+{b}={y},\quad T(x)={m}(x-{a})+{y},\quad T(x)={sp.latex(line)}",
        )
    elif kind == 1:
        task.ask(
            f"An welcher Stelle hat die Tangente die Steigung {m}? Bestimmen Sie den Berührpunkt.",
            3,
            "Setze die Ableitung gleich der gesuchten Steigung. Setze die erhaltene Stelle in f ein.",
            rf"2x={m},\quad \frac{{2x}}{{2}}=\frac{{{m}}}{{2}},\quad x={a},\quad f({a})={a}^2+{b}={y},\quad P({a}\mid {y})",
        )
    else:
        offset = rng.choice([0, 1, -1])
        task.given += rf",\quad g(x)={sp.latex(line + offset)}"
        task.ask(
            "Beurteilen Sie, ob g den Graphen von f berührt. Prüfen Sie Steigung und Punkthöhe.",
            4,
            "Gleiche Steigung ist nur an einer Stelle möglich. Dort müssen auch die Funktionswerte übereinstimmen. "
            + (
                "Beide Bedingungen sind erfüllt."
                if offset == 0
                else "Die Höhen unterscheiden sich."
            ),
            rf"f'(x)=2x,\quad g'(x)={m},\quad 2x={m},\quad \frac{{2x}}{{2}}=\frac{{{m}}}{{2}},\quad x={a},\quad f({a})={y},\quad g({a})={y + offset}",
        )
        task.curve("g", line + offset, -5, max(10,int(a)+2))
    task.curve("f", f, -5, max(10,int(a)+2))
    if kind != 2:
        task.curve("Tangente", line, a - 2, a + 2, solution=True)
    return task


def analysis_models(unit, a, b):
    t = sp.Symbol("t", positive=True)
    positive = "Es gilt t > 0."
    rows = {
        "1.1": (
            rf"f_t(x)=\frac{{t x^2+{b}}}{{{b}x^2+1}}",
            "den Zählerkoeffizienten",
            "den Grenzwert für x gegen unendlich",
            t / b,
            "Dividiere durch x². Alle Terme mit 1/x² verschwinden.",
            "Multipliziere den Grenzwert mit dem führenden Nennerkoeffizienten.",
        ),
        "1.2": (
            rf"f_t(x)=\frac{{(x-{b})(x+t)}}{{x-{b}}},\quad x\ne {b}",
            "den Parameter",
            "die Höhe der stetigen Ergänzung",
            b + t,
            "Kürze außerhalb der Lücke und bilde den Grenzwert an der ausgeschlossenen Stelle.",
            "Ziehe die bekannte x-Koordinate von der benötigten Höhe ab.",
        ),
        "1.3": (
            rf"f_t(x)=t x^2,\quad x_0=1,\quad h=1/{b}",
            "den Streckfaktor",
            "den linearen Näherungswert bei x₀+h",
            t * (1 + 2 / b),
            "Verwende f(1)+h·f′(1). Funktionswert und Steigung enthalten denselben Faktor t.",
            "Klammere t aus der Näherungsformel aus und dividiere durch den verbleibenden Faktor.",
        ),
        "1.4": (
            rf"B(x)=t x^2,\quad x\in[0,{b}]",
            "den Bestandsparameter",
            "die mittlere Änderungsrate",
            t * b,
            "Teile die Differenz der Bestände durch die Länge des Intervalls.",
            "Setze den Differenzenquotienten gleich der vorgegebenen Rate und teile durch die Intervalllänge.",
        ),
        "1.5": (
            rf"f_t(x)=t x^2+1,\quad x_0={b}",
            "den Koeffizienten",
            "die Tangentensteigung bei x₀",
            2 * t * b,
            "Leite nach x ab und setze die Stelle x₀ ein.",
            "Dividiere die Steigung durch das Doppelte der Stelle.",
        ),
        "1.6": (
            rf"f_t(x)=t x^{b}+3x,\quad x_0=1",
            "den Vorfaktor",
            "den Ableitungswert bei eins",
            b * t + 3,
            "Nutze Faktor-, Potenz- und Summenregel und setze x=1 ein.",
            "Ziehe den Beitrag des linearen Terms ab und teile durch den Exponenten.",
        ),
        "1.7": (
            rf"f_t(x)=(x+t)(x+{b}),\quad x_0=0",
            "den Parameter",
            "die Steigung bei null",
            t + b,
            "Die Produktregel ergibt die Summe der beiden linearen Faktoren, da ihre Ableitungen jeweils eins sind.",
            "Setze bei x=0 die Summe gleich der Zielsteigung und löse nach t auf.",
        ),
        "1.8": (
            rf"f_t(x)=(t x+{b})^2,\quad x_0=0",
            "den inneren Faktor",
            "die Steigung bei null",
            2 * t * b,
            "Leite das Quadrat außen ab und multipliziere mit der inneren Steigung t.",
            "Teile die geforderte Steigung durch den doppelten inneren Funktionswert bei null.",
        ),
        "1.9": (
            rf"f_t(x)=e^{{tx}}+{b}\sin(x),\quad x_0=0",
            "den Parameter im Exponenten",
            "die Steigung bei null",
            t + b,
            "Nutze Ketten- und Summenregel sowie exp(0)=cos(0)=1.",
            "Ziehe den Beitrag des Sinusterms von der Zielsteigung ab.",
        ),
        "1.10": (
            rf"f_t(x)=(x-t)^2+{b}",
            "den Scharparameter",
            "die x-Koordinate des globalen Minimums",
            t,
            "Ein Quadrat ist mindestens null. Es nimmt null an, wenn sein innerer Term verschwindet.",
            "Setze die bekannte Minimalstelle in x−t=0 ein.",
        ),
        "1.11": (
            rf"f_t(x)=x^3-t x^2+{b}",
            "den Parameter",
            "die x-Koordinate des Wendepunkts",
            t / 3,
            "Löse f″(x)=6x−2t=0. Die dritte Ableitung ist 6 und sichert den Krümmungswechsel.",
            "Setze die bekannte Wendestelle in die zweite Ableitung ein.",
        ),
        "1.12": (
            rf"f_t(x)=x^3-3t^2 x+{b}",
            "den Scharparameter",
            "den Abstand der beiden Extremstellen auf der x-Achse",
            2 * t,
            "Faktorisiere f′=3(x−t)(x+t). An beiden Nullstellen wechselt das Vorzeichen. Ihre x-Koordinaten sind −t und t.",
            "Halbiere den positiven Abstand.",
        ),
        "1.14": (
            rf"f'(x)=2tx,\quad f(0)={b}",
            "den Parameter des Ableitungsgraphen",
            "die Höhe des Graphen von f bei x=1",
            t + b,
            "Die Stammfunktionen von 2tx sind tx²+C. Der vorgegebene Punkt bestimmt C.",
            "Setze den zweiten Funktionswert in die rekonstruierte Funktion ein.",
        ),
        "1.15": (
            rf"f_t(x)=x^2-t,\quad x_0={b}",
            "den Parameter der Nullstellengleichung",
            "den ersten Newton-Näherungswert",
            (b + t / b) / 2,
            "Setze den Startwert in x₁=x₀−f(x₀)/f′(x₀) ein.",
            "Multipliziere die umgestellte Newton-Gleichung mit dem doppelten Startwert.",
        ),
        "1.16": (
            rf"f_t(x)=t x^2+x,\quad P=({b},y)\in G_f",
            "den quadratischen Koeffizienten",
            "die Höhe des vorgegebenen Punkts",
            t * b**2 + b,
            "Ein Punkt des Graphen erfüllt y=f(x). Setze die vorgegebene x-Koordinate ein.",
            "Subtrahiere den linearen Beitrag und teile durch das Quadrat der x-Koordinate.",
        ),
        "1.17": (
            rf"f_t(x)=(x-t)^2+{b}t",
            "den Parameter der Schar",
            "die Höhe des Tiefpunkts",
            b * t,
            "Der Tiefpunkt liegt bei x=t. Das Quadrat verschwindet dort. Alle Tiefpunkte liegen auf derselben Geraden.",
            "Teile die Tiefpunkthöhe durch den Steigungsfaktor der Ortsgeraden.",
        ),
        "1.18": (
            r"U=4t\,\mathrm m\quad\text{(rechteckiger Garten)}",
            "den Umfangsparameter",
            "die maximal mögliche Gartenfläche in m²",
            t**2,
            "Die Fläche ist x(2t−x). Ihr Maximum liegt bei der Quadratseite x=t.",
            "Ziehe wegen positiver Seitenlänge die positive Quadratwurzel.",
        ),
        "1.19": (
            rf"F'(x)={b}x,\quad F(0)=t",
            "den Anfangswert",
            "den Stammfunktionswert bei x=2",
            2 * b + t,
            "Integriere den linearen Term und nutze den Anfangswert als additive Konstante.",
            "Subtrahiere die Bestandsänderung vom Endwert.",
        ),
        "1.20": (
            rf"f_t(x)=t\cos({b}x),\quad F(0)=0,\quad F'=f_t",
            "den Vorfaktor",
            "den Wert von F bei π geteilt durch den doppelten inneren Faktor",
            t / b,
            "Integriere durch lineare Substitution. Am gefragten Punkt ist das Sinusargument π/2.",
            "Multipliziere den vorgegebenen Wert mit dem inneren Faktor.",
        ),
        "1.21": (
            rf"f_t(x)=t x,\quad x\in[0,{b}]",
            "den Steigungsfaktor",
            "das bestimmte Integral",
            t * b**2 / 2,
            "Eine Stammfunktion ist tx²/2. Werte sie an der oberen und unteren Grenze aus.",
            "Verdopple die Bilanz und teile durch das Quadrat der oberen Grenze.",
        ),
        "1.22": (
            rf"I(x)=\int_t^x {b}\,du",
            "die untere Integrationsgrenze",
            "den Wert der Integralfunktion bei x=0",
            -b * t,
            "Ein konstanter Integrand ergibt Höhe mal orientierte Intervallbreite. Bei 0 liegt die obere Grenze links von t.",
            "Dividiere durch den negativen konstanten Integranden.",
        ),
        "1.23": (
            rf"f_t(x)=t x,\quad g(x)=0,\quad 0\le x\le {b}",
            "die Steigung",
            "den Flächeninhalt zwischen beiden Graphen",
            t * b**2 / 2,
            "Die eingeschlossene Fläche ist ein Dreieck. Seine Höhe ist t mal Grundseite.",
            "Löse die Dreiecksformel nach der Steigung auf.",
        ),
        "1.24": (
            rf"B(0)=t\,\mathrm L,\quad r(x)={b}-2x\quad(\mathrm{{L/min}}),\quad 0\le x\le1",
            "den Anfangsbestand in Litern",
            "den Endbestand in Litern",
            t + b - 1,
            "Integriere die Rate von 0 bis 1. Addiere die Änderung zum Anfangsbestand.",
            "Ziehe die integrierte Änderung vom Endbestand ab.",
        ),
        "1.25": (
            rf"f_t(x)=t,\quad 0\le x\le {b},\quad\text{{Rotation der Fläche unter }} f_t\text{{ um die x-Achse}}",
            "den Radius",
            "das Rotationsvolumen",
            sp.pi * t**2 * b,
            "Die Querschnittsfläche beträgt πt². Multipliziere sie mit der Intervalllänge.",
            "Teile durch π mal Länge und ziehe die positive Quadratwurzel.",
        ),
    }
    given, param, out, expr, why, inv = rows[unit]
    return given, param, out, expr, positive, why, inv


def geometry_models(unit, a, b):
    t = sp.Symbol("t", positive=True)
    rows = {
        "2.1": (
            rf"u=(1,t,0),\quad v=(0,{b},1)",
            "die zweite Komponente von u",
            "das Skalarprodukt der beiden Spannvektoren",
            b * t,
            "Multipliziere gleichstellige Komponenten und addiere die Produkte.",
            "Teile das geforderte Skalarprodukt durch die zweite Komponente von v.",
        ),
        "2.2": (
            rf"g(s)=(1,0,0)+s(t,1,0),\quad P=g({b})",
            "die erste Richtungskomponente",
            "die x-Koordinate von P",
            1 + b * t,
            "Multipliziere den Richtungsvektor mit dem gegebenen Geradenparameter und addiere den Stützvektor.",
            "Ziehe die erste Stützkoordinate ab und teile durch den Geradenparameter.",
        ),
        "2.3": (
            rf"E:x+t y+z={b},\quad P=(0,1,y_P)\in E",
            "den Ebenenkoeffizienten",
            "die dritte Koordinate von P",
            b - t,
            "Setze die ersten beiden Koordinaten in die Ebene ein und löse nach der dritten auf.",
            "Setze alle drei Punktkoordinaten ein und isoliere t.",
        ),
        "2.4": (
            rf"g(r)=(r,0,0),\quad h(s)=(t,{b}+s,0)",
            "die erste Stützkoordinate von h",
            "die erste Koordinate des Schnittpunkts",
            t,
            "Für den Schnitt muss die zweite Koordinate verschwinden. Die erste Koordinate von h bleibt dabei konstant.",
            "Vergleiche die erste Schnittpunktkoordinate mit der ersten Komponente von h.",
        ),
        "2.5": (
            rf"g(s)=(s,0,{b}s),\quad E:z=t",
            "die Ebenenhöhe",
            "den Geradenparameter im Durchstoßpunkt",
            t / b,
            "Setze die Höhe auf der Geraden gleich der Ebenenhöhe.",
            "Multipliziere den gegebenen Schnittparameter mit der vertikalen Richtungskomponente.",
        ),
        "2.6": (
            rf"E:x+y=t,\quad F:z={b}",
            "die rechte Seite der ersten Ebene",
            "die x-Koordinate des Schnittgeradenpunkts mit zweiter Koordinate null",
            t,
            "Die Schnittgerade erfüllt beide Gleichungen. Setze die zweite Koordinate null und lies die erste ab.",
            "Setze den Schnittgeradenpunkt in E ein.",
        ),
        "2.7": (
            rf"u=({b},t,0),\quad v=(1,0,0),\quad \alpha=\angle(u,v)",
            "die zweite Richtungskomponente",
            "den Tangens des kleineren Richtungswinkels",
            t / b,
            "Beide Richtungen liegen in der xy-Ebene. Im Steigungsdreieck ist der Tangens der Quotient aus Höhenänderung und waagerechter Änderung.",
            "Multipliziere den Tangens mit der waagerechten Komponente.",
        ),
        "2.8": (
            rf"E:3x+4y=0,\quad P=(t,0,{b})",
            "die erste Koordinate von P",
            "den Abstand von P zur Ebene",
            3 * t / 5,
            "Setze P in die auf null gebrachte Ebenengleichung ein. Teile den Betrag durch die Normalenlänge 5.",
            "Da t positiv ist, entfällt der Betrag. Löse die lineare Abstandsgleichung.",
        ),
        "2.9": (
            rf"g(s)=(s,0,0),\quad P=(1,t,{b})",
            "die zweite Koordinate von P",
            "den Abstand von P zur Geraden",
            sp.sqrt(t**2 + b**2),
            "Der Lotfuß auf der x-Achse ist (1,0,0). Berechne die Länge des Lotvektors.",
            "Quadriere den Abstand, subtrahiere die quadrierte Höhe und ziehe die positive Wurzel.",
        ),
        "2.10": (
            rf"g(r)=(r,0,0),\quad h(s)=(0,s,{b}t)",
            "den Höhenfaktor",
            "den Abstand der windschiefen Geraden",
            b * t,
            "Die gemeinsame Lotrichtung ist vertikal. Die beiden Achsenprojektionen schneiden sich im Ursprung. Der Höhenunterschied ist deshalb der Abstand.",
            "Teile den Abstand durch den gegebenen Höhenfaktor vor t.",
        ),
        "2.11": (
            rf"K:(x-{b})^2+y^2=t",
            "die rechte Seite der Kreisgleichung",
            "den Kreisradius",
            sp.sqrt(t),
            "Vergleiche mit der Mittelpunktform. Die rechte Seite ist das Radiusquadrat.",
            "Quadriere den vorgegebenen Radius.",
        ),
        "2.12": (
            rf"K:x^2+y^2=t^2+{b * b},\quad g:y={b}",
            "den Kreisparameter",
            "die Länge der Sehne auf g",
            2 * t,
            "Einsetzen der Geraden liefert x²=t². Beide Schnittpunkte liegen auf derselben Höhe.",
            "Die halbe Sehnenlänge ist der positive x-Wert eines Schnittpunkts.",
        ),
        "2.13": (
            rf"K_1:x^2+y^2=t^2+{b * b},\quad K_2:(x-2t)^2+y^2=t^2+{b * b}",
            "den halben Mittelpunktabstand",
            "die gemeinsame x-Koordinate der beiden Schnittpunkte",
            t,
            "Subtrahiere die Kreisgleichungen. Die Mittelsenkrechte der Mittelpunkte enthält die Schnittpunkte.",
            "Auf der Mittelsenkrechten ist x die halbe Entfernung der Mittelpunkte.",
        ),
        "2.14": (
            rf"K:x^2+y^2={b * b},\quad P=(\sqrt{{{b * b}+t^2}},0)",
            "den Lageparameter von P",
            "die Länge einer Tangentenstrecke vom äußeren Punkt P",
            t,
            "Radius und Tangente stehen im Berührpunkt senkrecht. Die Tangentenlänge ist die Wurzel aus MP² minus Radius².",
            "Setze die Länge in den Satz des Pythagoras ein und verwende die positive Lösung.",
        ),
    }
    given, param, out, expr, why, inv = rows[unit]
    return given, param, out, expr, "Es gilt t > 0.", why, inv


def probability_models(unit, a, b):
    t = sp.Symbol("t", positive=True)
    n = 20 * b
    rows = {
        "3.1": (
            rf"N={n},\ n(A)={2 * b},\ n(B)={b}+t,\ n(A\cap B)={b}",
            "die zusätzliche Anzahl",
            "die Wahrscheinlichkeit für mindestens eines der Ereignisse",
            (2 * b + t) / n,
            "Addiere die beiden Anzahlen und ziehe die doppelt gezählten gemeinsamen Fälle ab. Teile durch N.",
            "Multipliziere mit N und löse die Gleichung der Anzahlen.",
        ),
        "3.2": (
            rf"N={n},\ n(A)={2 * b}+t,\ n(A\cap B)={b}",
            "den Parameter in der Zeilensumme",
            "die Anzahl im Feld A und nicht B",
            b + t,
            "Die beiden inneren Felder einer Zeile ergeben zusammen ihre Randsumme.",
            "Addiere das bekannte Schnittfeld zum gesuchten Feld und vergleiche mit der gegebenen Randsumme.",
        ),
        "3.3": (
            rf"n(B)={n},\ n(A\cap B)={b}t",
            "den Häufigkeitsfaktor",
            "die bedingte Wahrscheinlichkeit für A unter B",
            b * t / n,
            "Die Bedingung schränkt die Bezugsgruppe auf B ein. Teile die gemeinsame Anzahl durch die Anzahl in B.",
            "Multipliziere mit der Größe der Bezugsgruppe und teile durch den angegebenen Häufigkeitsfaktor.",
        ),
        "3.4": (
            rf"P(X=t)=1/{b},\quad P(X=0)=1-1/{b}",
            "den positiven Auszahlungsbetrag",
            "den Erwartungswert von X",
            t / b,
            "Multipliziere jede Auszahlung mit ihrer Wahrscheinlichkeit und addiere. Die Auszahlung null trägt nichts bei.",
            "Teile den Erwartungswert durch die Wahrscheinlichkeit der positiven Auszahlung.",
        ),
        "3.5": (
            rf"n=2,\quad p=t/{n},\quad X\sim B(n,p)",
            "den Zähler der Trefferchance",
            "die Wahrscheinlichkeit für zwei Treffer",
            (t / n) ** 2,
            "Bei zwei unabhängigen Versuchen ist die Wahrscheinlichkeit zweier Treffer das Produkt der Trefferchancen.",
            "Ziehe die positive Wurzel der Wahrscheinlichkeit und multipliziere mit dem Nenner.",
        ),
        "3.6": (
            rf"X\sim B(2,t/{n})",
            "den Zähler der Trefferchance",
            "die Wahrscheinlichkeit für mindestens einen Treffer",
            1 - (1 - t / n) ** 2,
            "Nutze das Gegenereignis, also zwei Nieten in Folge.",
            "Ziehe die Wurzel aus der Gegenwahrscheinlichkeit. Das ergibt die Nietenchance und damit die Trefferchance.",
        ),
        "3.7": (
            rf"X\sim B({n},t/{n})",
            "den Zähler der Trefferchance",
            "den Schwerpunkt des Histogramms",
            t,
            "Der Erwartungswert ist Versuchszahl mal Trefferwahrscheinlichkeit.",
            "Setze den Schwerpunkt gleich np und löse nach t auf.",
        ),
        "3.8": (
            rf"X\sim B({4 * b * b},1/2),\quad c=t",
            "den Sigma-Faktor",
            "den Radius der Sigma-Umgebung",
            t * b,
            "Die Standardabweichung ist die Wurzel aus np(1−p). Der Umgebungsradius ist c mal Standardabweichung.",
            "Teile den Radius durch die berechnete Standardabweichung.",
        ),
        "3.9": (
            rf"X\sim N({b},t^2),\quad x={b + 2}",
            "die Standardabweichung",
            "den standardisierten z-Wert der Grenze x",
            2 / t,
            "Ziehe den Mittelwert von der Grenze ab und teile durch die Standardabweichung.",
            "Dividiere den Abstand der Grenze zur Mitte durch den z-Wert.",
        ),
        "3.10": (
            rf"n={4 * b}t^2,\quad p=1/2\quad\text{{(unabhängige Versuche)}}",
            "den Größenfaktor der Stichprobe",
            "die theoretische Standardabweichung des simulierten Trefferanteils",
            1 / (4 * t * sp.sqrt(b)),
            "Die Streuung des Anteils ist die Wurzel aus p(1−p)/n. Größere Stichproben verringern sie.",
            "Quadriere die Formel und bestimme erst n, dann den positiven Faktor t.",
        ),
        "3.11": (
            rf"X\sim B(4t^2,1/2),\quad c={b}",
            "den Größenparameter der Stichprobe",
            "den Radius des c-Sigma-Prognosebereichs für die Trefferzahl",
            b * t,
            "Der ungerundete Bereich für die Trefferzahl hat Radius c mal Wurzel aus np(1−p).",
            "Dividiere den Radius durch c. Setze die erhaltene Streuung in die Binomialformel ein.",
        ),
        "3.12": (
            rf"n={n},\quad k={b}+t\quad\text{{Treffer}}",
            "die zusätzliche Trefferzahl",
            "den Punktschätzwert für den unbekannten Anteil",
            (b + t) / n,
            "Schätze den Anteil durch die relative Trefferhäufigkeit k/n.",
            "Multipliziere den geschätzten Anteil mit dem Stichprobenumfang und ziehe die feste Trefferzahl ab.",
        ),
    }
    given, param, out, expr, why, inv = rows[unit]
    domain = (
        f"Es gilt 0 < t ≤ {n}." if unit in ("3.5", "3.6", "3.7") else "Es gilt t > 0."
    )
    return given, param, out, expr, domain, why, inv
