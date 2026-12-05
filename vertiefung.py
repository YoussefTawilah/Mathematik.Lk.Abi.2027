"""Zusätzliche Fachübungen und mehrteilige Transferaufgaben."""
from random import Random

import plotly.graph_objects as go
import sympy as sp

from geometry import AID, Task as PlaneTask, Vec
from lernplots import Lot
from oberstufe import Task, X

L = sp.latex
FACH = {"1": "Analysis", "2": "Analytische Geometrie", "3": "Stochastik"}
UEBUNGEN = {"1.13": "Tangente durch einen vorgegebenen Punkt",
            "2.8": "Zwei Punkte mit gleichem Ebenenabstand",
            "3.6": "Eine Mindestwahrscheinlichkeit erreichen",
            "1.24": "Bestand aus einer wechselnden Rate",
            "2.9": "Lotfuß auf einer schrägen Geraden",
            "3.3": "Zwei Bezugsgruppen vergleichen"}
TRANSFER = {"1": "Regenbecken dimensionieren", "2": "Kürzester Anschluss an eine Leitung",
            "3": "Ein Warnsignal beurteilen"}


from pruefungsmodelle import FAMILIEN, generate

UEBUNGEN.update({unit: regular for unit,(regular,_,_) in FAMILIEN.items()})
TRANSFERAUSWAHL = {
    group: [original, *(transfer for unit,(_,transfer,_) in FAMILIEN.items() if unit.startswith(group+"."))]
    for group, original in TRANSFER.items()
}


def rate_task(a, b, transfer, offset):
    end = 2*b
    rate = a*(b-X)
    change = sp.integrate(rate, (X, 0, b))
    initial = a*b
    task = Task(rf"B(0)={initial}\,\mathrm{{m^3}},\quad r(t)={L(rate.subs(X,sp.Symbol('t')))}\,\mathrm{{m^3/h}},\quad 0\le t\le {end}")
    task.curve("Nettozufluss", rate, 0, end)
    for lo,hi,label,color in [(0,b,"Zufluss","#21876b"),(b,end,"Abfluss","#a14e38")]:
        task.figures.append((True,go.Scatter(x=[int(lo),int(hi)], y=[float(rate.subs(X,lo)),float(rate.subs(X,hi))],
                                             name=label, mode="lines", fill="tozeroy",line=dict(color=color))))
    task.axis_titles = ("Zeit t (h)", "Nettozufluss (m³/h)")
    task.ask("Ein Becken erhält Wasser. Bei negativer Nettorate fließt mehr ab als zu. Bestimmen und begründen Sie den Zeitpunkt des größten Bestands.", 3,
             "Die Steigung des Bestands ist die Nettorate. Bis zur Nullstelle wächst der Bestand, danach fällt er.",
             rf"B'(t)=r(t)\quad {a*b}-{a}t=0\quad {a*b}={a}t\quad \frac{{{a*b}}}{{{a}}}=\frac{{{a}t}}{{{a}}}\quad t={b}\,\mathrm{{h}}")
    total = initial + change
    task.ask("Berechnen Sie den größten Wasserbestand.", 3,
             f"Die Fläche zwischen Rate und Zeitachse von 0 bis {b} h ist ein Dreieck. Addiere diesen Zufluss zum Anfangsbestand.",
             rf"\Delta B=\int_0^{{{b}}}r(t)\,dt\quad \Delta B=\tfrac12\cdot {b}\cdot {a*b}={L(change)}\quad B({b})={initial}+{L(change)}={L(total)}\,\mathrm{{m^3}}")
    if transfer:
        cap = total + offset
        task.ask(f"Ein Planer schlägt {cap} m³ Fassungsvermögen vor, weil Anfangs- und Endbestand gleich sind. Beurteilen Sie seine Rechnung und die gewählte Größe.", 4,
                 "Die beiden Dreiecke haben gleich große Flächen mit verschiedenen Vorzeichen. Der Endbestand stimmt. Für die Größe des Beckens entscheidet der zwischenzeitliche Höchststand. "
                 + ("Der Entwurf reicht aus." if offset >= 0 else "Das Becken muss größer werden."),
                 rf"B({end})={initial}+{L(change)}-{L(change)}={initial}\quad V_{{\min}}={L(total)}\,\mathrm{{m^3}}\quad V_{{Plan}}-V_{{\min}}={L(cap)}-{L(total)}={offset}\,\mathrm{{m^3}}")
    return task


def line_task(a, b, transfer, offset):
    # Horizontaler Verlauf in der Höhe b, Lot hat auch eine vertikale Komponente.
    z = 2*b
    task = Task(rf"P=({a+1},{a-1},{z}),\quad g(t)=(t,t,{b})")
    task.visual = Lot((a+1,a-1,z),(0,0,b),(1,1,0))
    task.ask("Eine gerade Leitung verläuft entlang g. Bestimmen Sie den zu P nächstgelegenen Anschlusspunkt auf g und begründen Sie Ihre Wahl.", 4,
             "Jeder mögliche Anschluss hat die Form Q auf der Geraden. Am nächsten Punkt steht die Verbindung senkrecht zur Leitung. Das Skalarprodukt mit ihrer Richtung ist dort null.",
             rf"Q=(t,t,{b})\quad (Q-P)\cdot(1,1,0)=0\quad (t-{a+1})+(t-{a-1})=0\quad 2t-{2*a}=0\quad 2t={2*a}\quad \frac{{2t}}{{2}}=\frac{{{2*a}}}{{2}}\quad F=({a},{a},{b})")
    task.ask("Alle Koordinaten sind in Metern angegeben. Berechnen Sie die kürzeste Verbindungslänge.", 2,
             "Im Lotfuß stimmen die Höhen von P und F nicht überein. Berücksichtige alle drei Komponenten.",
             rf"P-F=({a+1}-{a},{a-1}-{a},{z}-{b})=(1,-1,{b})\quad d=\sqrt{{1^2+(-1)^2+{b}^2}}={L(sp.sqrt(2+b*b))}\,\mathrm m")
    if transfer:
        limit = a + offset
        task.visual.segment = (0,int(limit))
        t = min(a,limit)
        dist = sp.sqrt((a+1-t)**2+(a-1-t)**2+b*b)
        task.ask(f"Anschlüsse dürfen nur für 0 ≤ t ≤ {limit} gebaut werden. Bestimmen Sie den besten zulässigen Anschluss und die benötigte Kabellänge.", 4,
                 f"Für einen Punkt Q auf der Leitung steigt das Abstandsquadrat mit dem Abstand des Parameters von {a}. "
                 + ("Der Lotfuß liegt im erlaubten Abschnitt." if t==a else "Der Lotfuß liegt außerhalb. Der rechte Endpunkt ist ihm am nächsten."),
                 rf"|PQ|^2=(t-{a+1})^2+(t-{a-1})^2+{b*b}\quad |PQ|^2=2(t-{a})^2+{2+b*b}\quad t_{{\min}}={t}\quad Q=({t},{t},{b})\quad |PQ|=\sqrt{{2({t}-{a})^2+{2+b*b}}}={L(dist)}\,\mathrm m")
    return task


def signal_task(a, b, transfer, offset):
    # Absolute Häufigkeiten liefern genau dieselben Parameter wie das Diagramm.
    true, missed, false, quiet = 3*a, a, b, 5*b
    alarms, defects = true+false, true+missed
    task = Task(rf"\begin{{array}}{{c|rr}} &\text{{Signal}}&\text{{kein Signal}}\\\hline\text{{defekt}}&{true}&{missed}\\\text{{intakt}}&{false}&{quiet}\end{{array}}")
    task.ask("Ein Bauteil wird zufällig aus der Tabelle ausgewählt. Bestimmen Sie den Anteil erkannter Defekte und den Anteil tatsächlicher Defekte unter allen Signalen.", 4,
             "Für die Erkennungsrate liest du die Zeile der defekten Teile. Für die Aussagekraft eines Signals liest du die Spalte der gemeldeten Teile. Der Zähler ist beide Male derselbe.",
             rf"n(D)={true}+{missed}={defects}\quad P(S\mid D)=\frac{{{true}}}{{{defects}}}={L(true/defects)}\quad n(S)={true}+{false}={alarms}\quad P(D\mid S)=\frac{{{true}}}{{{alarms}}}={L(true/alarms)}")
    if transfer:
        inspected = 6*b
        task.ask(f"In einer zweiten Charge stehen dieselben {defects} defekten Teile jetzt {2*inspected} intakten gegenüber. Beide Signalraten bleiben gleich. Ermitteln Sie anhand erwarteter Anzahlen, wie verlässlich eine Meldung jetzt ist, und deuten Sie die Änderung.", 4,
                 "Die erwartete Zahl richtig gemeldeter Defekte bleibt gleich. Unter doppelt so vielen intakten Teilen entstehen im Mittel doppelt so viele Fehlmeldungen. Dadurch sinkt der Anteil echter Defekte unter den Signalen.",
                 rf"P(S\mid\bar D)=\frac{{{false}}}{{{inspected}}}\quad E_{{Fehl}}={2*inspected}\cdot\frac{{{false}}}{{{inspected}}}={2*false}\quad E_{{richtig}}={defects}\cdot\frac{{{true}}}{{{defects}}}={true}\quad P_2(D\mid S)=\frac{{{true}}}{{{true}+{2*false}}}={L(true/(true+2*false))}")
    for name, count in [("Richtige Meldungen",true),("Fehlmeldungen",false)]:
        vals=[int(count),int(count if name=="Richtige Meldungen" else 2*count)] if transfer else [int(count)]
        task.figures.append((True,go.Bar(x=list(range(1,len(vals)+1)),y=vals,name=name)))
    task.axis_titles=("Charge","Anzahl der Meldungen")
    return task


def build(topic, mode, seed):
    if any(topic in (regular, transfer) for regular,transfer,_ in FAMILIEN.values()):
        return generate(topic, mode, seed)
    rng = Random(seed)
    upper = 9 if mode == AID else 4
    a, b = [sp.Integer(rng.randint(2,upper)) for _ in range(2)]
    if mode != AID and topic in (TRANSFER["1"], UEBUNGEN["1.24"]):
        a *= 2
    if topic == UEBUNGEN["1.13"]:
        task = Task(rf"f(x)=x^2+{b},\quad P=(0,{b-a*a})")
        task.ask("Bestimmen Sie alle Tangenten an den Graphen, die durch P verlaufen.", 5,
                 "Nenne die unbekannte Berührstelle u. Die Ableitung liefert dort die Steigung. Setze P in die Tangentengleichung ein. Beide Vorzeichen ergeben eine eigene Tangente.",
                 rf"f'(u)=2u\quad T_u(x)=2u(x-u)+u^2+{b}\quad T_u(0)={b}-u^2\quad {b}-u^2={b-a*a}\quad u^2={a*a}\quad u=\pm {a}\quad T_1(x)={L(2*a*X+b-a*a)}\quad T_2(x)={L(-2*a*X+b-a*a)}")
        task.curve("Parabel",X**2+b,-a-1,a+1)
        for u in (-a,a):
            task.curve(f"Tangente bei {u}",2*u*X+b-a*a,-a-1,a+1,solution=True)
        return task
    if topic == UEBUNGEN["2.8"]:
        task = Task(rf"E:3x+4y={5*b},\quad P_s=(0,0,s),\quad Q_t=(t,0,0)")
        task.ask("Begründen Sie, warum der Abstand von P zur Ebene für alle s gleich ist. Bestimmen Sie alle t, für die Q denselben Abstand hat.", 5,
                 "Die Normale besitzt keine z-Komponente. Beim Einsetzen von P fällt die Höhe weg. Der Betrag bei Q liefert zwei Vorzeichen, denn Q kann auf beiden Seiten der Ebene liegen.",
                 rf"d(P_s,E)=\frac{{|0+0+0s-{5*b}|}}{{\sqrt{{3^2+4^2}}}}={b}\quad \frac{{|3t-{5*b}|}}{{5}}={b}\quad |3t-{5*b}|={5*b}\quad 3t-{5*b}=-{5*b}\Rightarrow 3t=0\Rightarrow t=0\quad 3t-{5*b}={5*b}\Rightarrow 3t={10*b}\Rightarrow t=\frac{{{10*b}}}{{3}}")
        task.visual = PlaneTask(Vec([3,4,0]), Vec([0,0,a]), 5*b)
        task.given += rf",\quad \text{{Grafik exemplarisch für }}s={a}"
        return task
    if topic == UEBUNGEN["3.6"]:
        n = a+1
        threshold = 1 - sp.Rational(1,2)**n
        task = Task(rf"p=\tfrac12,\quad P(X\ge 1)\ge {L(threshold)}")
        task.ask("Wie oft muss eine faire Münze mindestens unabhängig geworfen werden, damit die Wahrscheinlichkeit für mindestens einmal Kopf die Vorgabe erfüllt? Begründen Sie die Minimalität.", 4,
                 "Im Gegenereignis fällt jedes Mal Zahl. Seine Wahrscheinlichkeit halbiert sich bei jedem zusätzlichen Wurf. Prüfe den ersten passenden Wert und seinen Vorgänger.",
                 rf"P(X\ge1)=1-(1/2)^n\quad (1/2)^n\le {L(1-threshold)}\quad (1/2)^{{{n-1}}}={L(2*(1-threshold))}>{L(1-threshold)}\quad (1/2)^{{{n}}}={L(1-threshold)}\quad n_{{\min}}={n}")
        return task
    if topic in TRANSFER.values():
        group = next(k for k,v in TRANSFER.items() if v==topic)
        transfer = True
    else:
        group = next(k[0] for k,v in UEBUNGEN.items() if v==topic)
        transfer = False
    offset = rng.choice([-1,1])
    task = {"1":rate_task,"2":line_task,"3":signal_task}[group](a,b,transfer,offset)
    if transfer and mode == AID:
        if group == "1":
            gain = a*b*b/2
            first = b*(1-1/sp.sqrt(2))
            task.ask("Bestimmen Sie auf zwei Dezimalstellen, wann erstmals die Hälfte des maximalen zusätzlichen Wasservolumens erreicht ist.", 4,
                     "Integriere die Rate bis zur unbekannten Zeit. Die quadratische Gleichung hat zwei Lösungen, weil der Bestand wieder sinkt. Wähle die Zeit vor dem Maximum.",
                     rf"\Delta B(t)={a*b}t-\frac{{{a}}}2t^2\quad \Delta B(t)=\frac{{{L(gain)}}}2\quad (t-{b})^2=\frac{{{b*b}}}2\quad t={b}\pm\frac{{{b}}}{{\sqrt2}}\quad t_1={L(first)}\approx {float(first):.2f}\,\mathrm h")
        elif group == "2":
            dist = sp.sqrt(2*(min(a,a+offset)-a)**2+2+b*b)
            length = sp.ceiling(11*dist)/10
            task.ask("Für die Montage werden zehn Prozent Reserve auf den besten zulässigen Anschluss aufgeschlagen. Kabel wird in Schritten von 0,1 m verkauft. Bestimmen Sie die kleinste Bestelllänge.", 3,
                     "Rechne mit der exakten Anschlusslänge weiter. Die Bestellung muss die Reserve vollständig abdecken, also runde auf den nächsten verfügbaren Zehntelmeter auf.",
                     rf"l_{{Bedarf}}=1{{,}}10\cdot {L(dist)}\,\mathrm m\quad 10l_{{Bedarf}}={L(11*dist)}\quad l_{{Bestellung}}=\frac{{\lceil {L(11*dist)}\rceil}}{{10}}={L(length)}\,\mathrm m")
        else:
            prob = 3*a/(3*a+2*b)
            result = 1-(1-prob)**3
            task.ask("Drei gemeldete Teile werden aus dem Modell der zweiten Charge unabhängig mit Zurücklegen ausgewählt. Bestimmen Sie die Wahrscheinlichkeit, dass mindestens ein Teil defekt ist.", 3,
                     "Die Auswahl umfasst ausschließlich gemeldete Teile. Verwende deshalb den Anteil defekter Teile unter den Meldungen. Im Gegenereignis sind alle drei Teile intakt.",
                     rf"p={L(prob)}\quad P(0)=(1-{L(prob)})^3={L(1-result)}\quad P(X\ge1)=1-{L(1-result)}={L(result)}\approx {float(100*result):.2f}\,\%")
    if transfer and rng.randrange(3)==0:
        from perspektivwechsel import transferfrage
        transferfrage(task, {"1":"becken","2":"leitung","3":"signal"}[group], a,b,offset)
    return task
