"""Zusammenhängende Aufgabensätze mit gemeinsamem Sachkontext."""
from random import Random

import sympy as sp

from geometry import AID
from oberstufe import Task, X
from pruefungsmodelle import Raumskizze, BLUE, GOLD

TITEL = {"1": "Ein Solarspeicher im Tagesverlauf",
         "2": "Zwei Kamerawagen auf einer Bühne",
         "3": "Die Spielregeln eines Glücksrads"}
L = sp.latex


def speicher(a, b, delta):
    # Die verfügbare Energie wird zunächst ohne Kapazitätsgrenze modelliert.
    rate = a * (b - X)
    zuwachs = sp.integrate(rate, (X, 0, b))
    start = a*b
    maximum = start + zuwachs
    grenze = maximum + delta
    task = Task(rf"r(t)={L(rate.subs(X, sp.Symbol('t')))},\quad 0\le t\le {2*b},\quad B(0)={start}\,\mathrm{{kWh}}")
    task.curve("Nettoleistung", rate, 0, 2*b)
    task.axis_titles = ("Zeit t (h)", "Nettoleistung (kW)")
    task.ask("Die Nettoleistung r eines Solarspeichers ist positiv beim Laden und negativ beim Entladen. Bestimmen Sie, wann er vom Laden zum Entladen wechselt.", 3,
             "Setze die Leistung null. Vor dieser Stelle ist die Klammer positiv, danach negativ.",
             rf"{L(sp.expand(rate).subs(X,sp.Symbol('t')))}=0\quad {a*b}={a}t\quad t=\frac{{{a*b}}}{{{a}}}={b}\,\mathrm h")
    task.ask("Berechnen Sie mit dem Zeitpunkt aus a) die bis dahin hinzugewonnene Energie und den höchsten Speicherstand. Nehmen Sie zunächst unbegrenzte Kapazität an.", 4,
             "Integriere die Leistung über die Ladephase. Addiere die gewonnene Energie zum Anfangsbestand.",
             rf"\Delta B=\int_0^{{{b}}}r(t)\,dt\quad \Delta B=\left[{a*b}t-\tfrac{{{a}}}2t^2\right]_0^{{{b}}}\quad \Delta B={a*b*b}-\tfrac{{{a*b*b}}}2={L(zuwachs)}\quad B_{{max}}={start}+{L(zuwachs)}={L(maximum)}\,\mathrm{{kWh}}")
    task.ask(f"Der reale Speicher fasst {grenze} kWh. Überschüssige Energie wird abgegeben. Ermitteln Sie mit b), wie viel Energie während der Ladephase abgegeben wird.", 3,
             "Nur der positive Überschuss über die Kapazität geht verloren.",
             rf"E_{{ab}}=\max(0,B_{{max}}-C)\quad E_{{ab}}=\max(0,{L(maximum)}-{L(grenze)})={max(0,-delta)}\,\mathrm{{kWh}}")
    task.ask("„Am Ende ist der Speicher wieder genauso voll wie zu Beginn.“ Beurteilen Sie diese Aussage für den realen Speicher. Begründen Sie mit der Energiebilanz.", 4,
             "Die zweite Dreiecksfläche hat den gleichen Betrag wie die erste. Bereits abgegebene Energie steht beim Entladen nicht mehr zur Verfügung. "
             + ("Die Aussage stimmt." if delta >= 0 else "Der Endbestand ist kleiner. Die Aussage stimmt nicht."),
             rf"\int_{{{b}}}^{{{2*b}}}r(t)\,dt=-{L(zuwachs)}\quad B_{{Ende}}={start}+{L(zuwachs)}-{max(0,-delta)}-{L(zuwachs)}={start-max(0,-delta)}\,\mathrm{{kWh}}")
    return task


def wagen(a, b, delta):
    # Verschiedene Startzeiten an derselben Kreuzung, auf derselben Höhe.
    t = sp.Symbol("t", real=True)
    mid = a+b
    end = mid+2*b
    square = (t-a)**2+(t-a-2*b)**2
    distance = sp.sqrt(square.subs(t,mid))
    limit = b+delta
    relation = r"\ge" if distance >= limit else "<"
    task = Task(rf"A(t)=(t,{a},0),\quad B(t)=({a},t-{2*b},0),\quad 0\le t\le {end}")
    task.visual = Raumskizze([("Weg A",[(0,a,0),(end,a,0)],BLUE,False),
                              ("Weg B",[(a,-2*b,0),(a,end-2*b,0)],GOLD,False),
                              ("Kürzeste Verbindung",[(mid,a,0),(a,mid-2*b,0)],GOLD,True)])
    task.ask("Zwei Kamerawagen werden als Punkte modelliert. Die Koordinaten sind in Metern, t in Sekunden seit dem gemeinsamen Start. Bestimmen Sie den Kreuzungspunkt ihrer Fahrspuren.", 2,
             "Auf der ersten Spur bleibt y fest, auf der zweiten x. Setze beide festen Koordinaten zusammen.",
             rf"y_A={a}\quad x_B={a}\quad S=({a},{a},0)")
    task.ask("Bestimmen Sie für jeden Wagen, wann er den Punkt aus a) erreicht. Begründen Sie, ob es zu einem Zusammenstoß kommt.", 3,
             "Setze bei A die x-Koordinate und bei B die y-Koordinate des Kreuzungspunkts ein. Nur hier könnten die Wagen zusammentreffen. Sie passieren ihn zu verschiedenen Zeiten.",
             rf"t_A={a}\quad t_B-{2*b}={a}\quad t_B={a}+{2*b}={a+2*b}\quad t_B-t_A={2*b}\,\mathrm s")
    task.ask("Ermitteln Sie, wann die beiden Wagen einander am nächsten sind. Berechnen Sie diesen kleinsten Abstand.", 5,
             "Vergleiche Positionen zur selben Zeit. Minimiere das Abstandsquadrat durch quadratische Ergänzung. Der quadratische Term wird im zulässigen Zeitintervall null.",
             rf"d^2(t)=(t-{a})^2+({a+2*b}-t)^2\quad d^2(t)=2(t-{mid})^2+{2*b*b}\quad t_{{min}}={mid}\,\mathrm s\quad d_{{min}}=\sqrt{{{2*b*b}}}={L(distance)}\,\mathrm m")
    task.ask(f"Die Regie fordert während der gesamten Fahrt mindestens {limit} m Abstand zwischen den Wagen. Beurteilen Sie, ob die Fahrt freigegeben werden kann und ob allein die Rechnung aus b) dafür genügt.", 3,
             "Verschiedene Durchfahrtszeiten schließen nur eine Kollision aus. Für den Sicherheitsabstand vergleiche die Quadrate der positiven Längen. "
             + ("Die Fahrt kann freigegeben werden." if distance >= limit else "Der Abstand wird unterschritten."),
             rf"d_{{min}}^2={2*b*b}\quad d_{{Soll}}^2={limit}^2={limit**2}\quad {2*b*b} {relation} {limit**2}")
    return task


def rad(a, b, delta):
    p = sp.Rational(1,b)
    jackpot = a*b*b
    anteil = 1-(1-p)**2
    neu = a+delta
    wert = sp.factor(jackpot*p*p-neu)
    task = Task(rf"P(\text{{Treffer}})=\tfrac1{{{b}}},\quad J={jackpot}\,\text{{€}}")
    task.ask("Ein Glücksrad wird zweimal unabhängig gedreht. Bestimmen Sie die Wahrscheinlichkeit für zwei Treffer.", 2,
             "Multipliziere die beiden Trefferwahrscheinlichkeiten entlang des Pfads Treffer–Treffer.",
             rf"P(TT)=\tfrac1{{{b}}}\cdot\tfrac1{{{b}}}={L(p*p)}")
    task.ask("Berechnen Sie die Wahrscheinlichkeit für mindestens einen Treffer. Wie groß ist damit die Wahrscheinlichkeit für genau einen?", 3,
             "Das Gegenereignis sind zwei Fehlversuche. Ziehe anschließend den Doppeltreffer aus a) ab.",
             rf"P(0)=(1-\tfrac1{{{b}}})^2={L((1-p)**2)}\quad P(\ge1)=1-{L((1-p)**2)}={L(anteil)}\quad P(1)={L(anteil)}-{L(p*p)}={L(anteil-p*p)}")
    task.ask("Nur bei zwei Treffern wird der Jackpot J ausgezahlt, sonst nichts. Bestimmen Sie den fairen Einsatz für eine Runde mit zwei Drehungen.", 3,
             "Ein fairer Einsatz entspricht der mittleren Auszahlung. Gewichtet wird nur der Doppeltreffer aus a).",
             rf"E(A)={jackpot}\cdot {L(p*p)}+0\cdot(1-{L(p*p)})={a}\,\text{{€}}")
    task.ask(f"Die Runde kostet nun {neu} €. Die Werbung meldet schon bei mindestens einem Treffer „gewonnen“. Beurteilen Sie die Werbung und entscheiden Sie anhand des erwarteten Nettogewinns, für wen der neue Preis langfristig vorteilhaft ist.", 5,
             "Bei genau einem Treffer erscheint eine Gewinnmeldung ohne Auszahlung. Ziehe den Preis vom Erwartungswert aus c) ab. "
             + ("Der Spieler ist im Mittel im Vorteil." if wert>0 else "Der Veranstalter ist im Mittel im Vorteil."),
             rf"P(\text{{Meldung ohne Auszahlung}})={L(anteil)}-{L(p*p)}={L(anteil-p*p)}\quad E(G)={a}-{neu}={wert}\,\text{{€}}")
    return task


def build(topic, mode, seed):
    rng = Random(seed)
    upper = 8 if mode == AID else 4
    a = sp.Integer(rng.randint(2,upper))
    b = sp.Integer(rng.randint(2,upper))
    delta = rng.choice((-1,1))
    if topic == TITEL["1"]:
        return speicher(a,b,delta)
    if topic == TITEL["2"]:
        return wagen(a,b,0 if delta<0 else b)
    if topic == TITEL["3"]:
        return rad(a,b,delta)
    raise ValueError(f"Unbekannter Aufgabensatz: {topic}")
