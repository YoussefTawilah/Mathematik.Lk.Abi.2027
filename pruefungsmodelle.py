"""Eigene, parametrisierte Aufgabenfamilien für Grundverfahren und Transfer."""
from dataclasses import dataclass
from random import Random

import plotly.graph_objects as go
import sympy as s
from geometry import AID
from oberstufe import Task, X
from figure import path, display_plane, BLUE, MINT, GOLD

L = s.latex


@dataclass
class Raumskizze:
    objects: list

    def display(self, key, reveal):
        fig = go.Figure()
        for name, points, color, hidden in self.objects:
            if reveal or not hidden:
                path(fig, points, name, color, label=name if len(points)==1 else None)
        display_plane(fig,key)


def bogen(a,b,extended,aid):
    h = 3*b
    r = 2*a
    f = h*(1-X**2/r**2)
    task = Task(rf"f(x)={L(f)},\quad -{r}\le x\le {r}\quad (x,y\text{{ in m}})")
    task.curve("Bogenprofil",f,-r,r)
    task.ask("Ein Torbogen folgt dem Graphen von f. Bestimmen Sie Höhe und lichte Breite am Boden.",3,
             "Der Scheitel liegt über der Mitte. An den beiden Bodenpunkten ist die Höhe null. Ihre Entfernung ergibt die Breite.",
             rf"f(0)={h}\quad 1-x^2/{r*r}=0\quad x=\pm {r}\quad B={r}-(-{r})={2*r}\,\mathrm m")
    task.ask("Ein achsenparalleles Rechteck steht mittig unter dem Bogen. Ermitteln Sie seine größtmögliche Fläche.",5,
             "Wähle die halbe Breite x. Die Höhe ist f(x). An beiden Rändern des zulässigen Intervalls ist die Fläche null. Die einzige innere Extremstelle ist deshalb das Maximum.",
             rf"A(x)=2x f(x)={L(s.expand(2*X*f))}\quad A'(x)={L(s.diff(2*X*f,X).expand())}\quad A'(x)=0\Rightarrow x^2={L(r*r/3)}\quad x={L(r/s.sqrt(3))}\quad f(x)={2*b}\quad A_{{max}}={L(4*b*r/s.sqrt(3))}\,\mathrm{{m^2}}")
    if extended:
        task.ask(f"Eine Lieferung hat rechteckigen Querschnitt. Sie ist {r} m breit und {2*b} m hoch. Ermitteln Sie, um wie viele Meter ihre Mitte höchstens seitlich versetzt sein darf.",5,
                 "Prüfe die obere Ecke, die weiter von der Mitte entfernt ist. Der horizontale Abstand dieser Ecke beträgt halbe Breite plus Versatz. Beim Grenzfall liegt sie auf dem Bogen.",
                 rf"f(x)={2*b}\quad 1-x^2/{r*r}=2/3\quad x={L(r/s.sqrt(3))}\quad v_{{max}}+{a}={L(r/s.sqrt(3))}\quad v_{{max}}={L(r/s.sqrt(3)-a)}\,\mathrm m")
        edge=float(r/s.sqrt(3))
        task.figures.append((True,go.Scatter(x=[edge-float(r),edge,edge,edge-float(r),edge-float(r)],y=[0,0,int(2*b),int(2*b),0],mode="lines",name="Lieferung beim maximalen Versatz")))
    return task


def rampe(a,b,extended,aid):
    length=4*a
    height=b
    u=X/length
    f=height*(3*u**2-2*u**3)
    task=Task(rf"f(x)={L(f)},\quad 0\le x\le {length}\quad (x,y\text{{ in m}})")
    task.curve("Höhenprofil",f,0,length)
    task.ask("Zeigen Sie, dass dieses Wegstück an beiden Enden ohne Knick in waagerechte Wege übergeht. Geben Sie den Höhengewinn an.",3,
             "Vergleiche die Tangentensteigungen mit null und die Funktionswerte miteinander.",
             rf"f'(x)={L(s.factor(s.diff(f,X)))}\quad f'(0)=f'({length})=0\quad f({length})-f(0)={height}-0={height}\,\mathrm m")
    peak=3*height/(2*length)
    task.ask("Bestimmen und begründen Sie die größte Steigung auf dem Wegstück.",4,
             "Gesucht ist das Maximum der Ableitung. Ihr Graph ist eine nach unten geöffnete Parabel. Die Randwerte sind beide null.",
             rf"f''(x)={L(s.factor(s.diff(f,X,2)))}\quad f''(x)=0\Rightarrow x={length//2}\quad f'({length//2})={L(peak)}")
    if extended:
        factor=s.Rational(5,4)
        limit=factor*height/length
        task.ask(f"Für den Entwurf gilt an jeder Stelle eine Obergrenze von {L(100*limit)} Prozent. Ein Planer prüft nur den mittleren Anstieg. Beurteilen Sie sein Vorgehen und bestimmen Sie die kürzeste zulässige Länge bei gleicher Höhe und gleicher Profilform.",6,
                 "Der Mittelwert unterschätzt die steilste Stelle. Ersetze die Länge im Profil durch ℓ. Die größte Steigung liegt weiterhin auf halber Strecke. Löse die Bedingung für diesen Wert.",
                 rf"m_{{mittel}}={L(height/length)}<{L(limit)}<{L(peak)}\quad f_\ell(x)={height}\left(3(x/\ell)^2-2(x/\ell)^3\right)\quad f'_\ell(\ell/2)=\frac{{3\cdot {height}}}{{2\ell}}\quad \frac{{{3*height}}}{{2\ell}}\le {L(limit)}\quad \ell\ge {L(3*height/(2*limit))}\,\mathrm m")
    return task


def schatten(a,b,extended,aid):
    task=Task(rf"P=(0,0,{b}),\quad v=(2,1,-1),\quad E:x={a}\quad (\mathrm m)")
    task.ask("Ein Lichtstrahl beginnt bei P und verläuft in Richtung v. Bestimmen Sie seinen Schnittpunkt mit der unbegrenzten Ebene E.",3,
             "Jeder Punkt des Strahls hat die Form P+t v mit t ≥ 0. Die x-Koordinate legt t eindeutig fest.",
             rf"g(t)=(2t,t,{b}-t)\quad 2t={a}\quad t=\frac{{{a}}}2\quad S=({a},{L(a/2)},{L(b-a/2)})")
    wall=b-1
    task.visual=Raumskizze([("P",[(0,0,b)],GOLD,False),("Lichtstrahl",[(0,0,b),(2*b,b,0)],BLUE,False),
        ("Wand",[(a,0,0),(a,a,0),(a,a,wall),(a,0,wall),(a,0,0)],MINT,False),("S",[(a,a/2,b-a/2)],GOLD,True)])
    if extended:
        task.ask(f"Die tatsächliche Wand reicht von y = 0 bis y = {a} und von z = 0 bis z = {wall}. Prüfen Sie, ob der Strahl die Wand einschließlich ihres Randes trifft, bevor oder sobald er den Boden erreicht.",4,
                 "Die Lage auf der Ebene allein genügt nicht. Vergleiche beide übrigen Koordinaten mit den Wandgrenzen. Bei negativer Schnitthöhe trifft der Strahl schon vorher den Boden. "
                 + ("Der Punkt liegt auf der Wand." if 0<=b-a/2<=wall else "Der Schnittpunkt liegt außerhalb der Wand."),
                 rf"0\le {L(a/2)}\le {a}\quad z_S={L(b-a/2)}\quad t_{{Boden}}={b}\quad t_E={L(a/2)}")
        task.ask("Die Wand wird parallel verschoben. Bestimmen Sie alle positiven x-Positionen, bei denen der Strahl noch auf die Wand trifft. Die y- und z-Grenzen bleiben gleich.",5,
                 "Bei Wandposition w ist t=w/2. Übersetze Höhe und Breite in Bedingungen für w und bilde die Schnittmenge.",
                 rf"0\le w/2\le {a}\Rightarrow 0\le w\le {2*a}\quad 0\le {b}-w/2\le {wall}\Rightarrow 2\le w\le {2*b}\quad 2\le w\le {2*min(a,b)}")
    return task


def pyramide(a,b,extended,aid):
    h=2*b
    task=Task(rf"A=(-{a},-{a},0),\ B=({a},-{a},0),\ C=({a},{a},0),\ D=(-{a},{a},0),\ S=(0,0,{h})")
    task.ask("Die fünf Punkte begrenzen eine quadratische Pyramide (1 LE = 1 m). Bestimmen Sie eine Koordinatengleichung der Seitenebene BCS.",4,
             "BC verläuft in y-Richtung. Die Ebenengleichung enthält deshalb keinen y-Term. Setze B und S ein, um die Koeffizienten zu prüfen.",
             rf"\overrightarrow{{BC}}=(0,{2*a},0)\quad \overrightarrow{{BS}}=(-{a},{a},{h})\quad \vec n=({h},0,{a})\quad E:{h}x+{a}z={h*a}")
    base=[(-a,-a,0),(a,-a,0),(a,a,0),(-a,a,0)]
    objects=[("Grundfläche",base+[base[0]],BLUE,False)]
    objects.extend((n,[p,(0,0,h)],MINT,False) for n,p in zip(["AS","BS","CS","DS"],base))
    if extended:
        task.ask(f"Eine waagerechte Platte wird auf der Höhe z = {b} m eingepasst. Bestimmen Sie ihre Seitenlänge und erläutern Sie, warum über ihr nur ein Achtel des ursprünglichen Volumens liegt.",4,
                 "Auf halber Höhe halbiert sich jede horizontale Länge. Die Grundfläche der kleinen Pyramide ist ein Viertel so groß und ihre Höhe halb so groß.",
                 rf"x={a}(1-z/{h})\quad x({b})={L(a/2)}\quad l=2\cdot {L(a/2)}={a}\,\mathrm m\quad V_{{oben}}/V=(1/2)^2\cdot(1/2)=1/8")
        task.ask("Die Platte soll nun das Innenvolumen halbieren. Leiten Sie die erforderliche Höhe her und vergleichen Sie sie mit der Höhe der ersten Platte.",5,
                 "Über der Platte liegt eine ähnliche Pyramide. Ihr Höhenverhältnis ist gleichzeitig ihr Längenverhältnis. Für das Volumen muss dieser Faktor kubiert werden.",
                 rf"k=({h}-z)/{h}\quad k^3=1/2\quad k=\sqrt[3]{{1/2}}\quad z={h}(1-\sqrt[3]{{1/2}})<{b}\,\mathrm m")
        if aid:
            task.ask(f"Die Ebenen Eₖ mit {h}x + ky + {a}z = {h*a} drehen sich um eine gemeinsame Gerade. Bestimmen Sie diese Gerade und untersuchen Sie, ob der Schnittwinkel mit der Bodenebene bei k und −k gleich groß ist.",5,
                     "Ein gemeinsamer Punkt erfüllt die Gleichung für jeden Parameter. Subtrahiere die Gleichungen für k=1 und k=0. Prüfe danach, dass jeder Punkt der gefundenen Geraden für alle k die Gleichung erfüllt. Beim Winkel tritt k nur quadriert auf.",
                     rf"E_1-E_0:\ y=0\quad {h}x+{a}z={h*a}\quad g(t)=({a}t,0,{h}(1-t))\quad {h}({a}t)+k\cdot0+{a}\cdot{h}(1-t)={h*a}\quad \cos(\alpha_k)=\frac{{{a}}}{{\sqrt{{{h*h}+k^2+{a*a}}}}}\quad \alpha_k=\alpha_{{-k}}")
        section=[(x/2,y/2,b) for x,y,_ in base]
        objects.append(("Platte auf halber Höhe",section+[section[0]],GOLD,True))
    task.visual=Raumskizze(objects)
    return task


def spiel(a,b,extended,aid):
    prize=a*b
    task=Task(rf"P(R)=1/{a},\quad G={prize}\,\mathrm{{Euro}}")
    task.ask("Ein Glücksrad wird zweimal unabhängig gedreht. Nur bei zweimal Rot wird der Betrag G ausgezahlt. Bestimmen Sie den fairen Einsatz für eine Runde.",3,
             "Zum Gewinn führen zwei rote Ergebnisse hintereinander. Bei einem fairen Spiel entspricht der Einsatz der mittleren Auszahlung.",
             rf"p_G=\frac1{{{a}}}\cdot\frac1{{{a}}}={L(1/a**2)}\quad E(Geld)={prize}\cdot {L(1/a**2)}+0\cdot(1-{L(1/a**2)})={L(b/a)}\,\mathrm{{Euro}}")
    if extended:
        task.ask("Eine Spielerin sieht das erste Ergebnis. Nach Rot darf sie sofort einen festen Betrag K nehmen oder die zweite Drehung spielen. Nach einer ersten Niete gibt es nichts. Bestimmen Sie K so, dass beide Optionen nach Rot denselben Erwartungswert besitzen.",4,
                 "Nach dem ersten Rot bleibt nur eine unsichere Drehung. Vergleiche die sichere Auszahlung mit dem bedingten Erwartungswert.",
                 rf"E(Geld\mid R_1)={prize}\cdot\frac1{{{a}}}+0\cdot(1-1/{a})\quad K={b}\,\mathrm{{Euro}}")
        task.ask("Vergleichen Sie bei diesem K die Strategien „nach Rot immer auszahlen“ und „immer weiterspielen“. Welche würden Sie bei gleichem Einsatz einer risikoscheuen Person empfehlen? Begründen Sie anhand der Varianzen.",5,
                 "Beide Strategien liefern über alle Runden denselben Mittelwert. Für die Streuung benötigt man zusätzlich die mittlere quadrierte Auszahlung. Die sichere Wahl nach Rot hat die kleinere Varianz.",
                 rf"\mu={L(b/a)}\quad V_{{Stopp}}={b}^2/{a}-({L(b/a)})^2={L(b**2/a-(b/a)**2)}\quad V_{{weiter}}={prize}^2/{a*a}-({L(b/a)})^2={L(b**2-(b/a)**2)}")
    task.figures.append((True,go.Bar(x=[0,int(prize)],y=[float(1-1/a**2),float(1/a**2)],name="Zwei Drehungen")))
    task.axis_titles=("Auszahlung (€)","Wahrscheinlichkeit")
    return task


def kontrolle(a,b,extended,aid):
    n=a+2
    p=1/b
    zero=(1-p)**n
    one=n*p*(1-p)**(n-1)
    task=Task(rf"n={n},\quad p={L(p)},\quad X\sim B(n,p)")
    task.ask("Ein Los wird angenommen, falls unter n unabhängig ausgewählten Teilen höchstens eines einen Fehler hat. Bestimmen Sie die Annahmewahrscheinlichkeit.",3,
             "Die Fälle null Fehler und genau ein Fehler schließen sich aus. Im zweiten Fall gibt es n Positionen für das fehlerhafte Teil.",
             rf"P(X=0)=(1-{L(p)})^{{{n}}}={L(zero)}\quad P(X=1)={n}\cdot {L(p)}(1-{L(p)})^{{{n-1}}}={L(one)}\quad P(X\le1)={L(zero+one)}")
    if extended:
        task.ask("Deuten Sie den Term (1−p)ⁿ⁻¹ · p im Sachzusammenhang. Eine Schülerin verwendet ihn für die Ablehnungswahrscheinlichkeit. Beurteilen Sie das.",3,
                 "Ein mögliches Ereignis ist ein Fehler ausschließlich beim letzten Teil. Es gibt n mögliche Einzelpositionen. Abgelehnt wird erst ab zwei Fehlern.",
                 rf"P(\text{{nur letztes Teil fehlerhaft}})=(1-p)^{{n-1}}p\quad P(\text{{Ablehnung}})=1-P(X\le1)={L(1-zero-one)}")
        target=s.Rational(95,100) if aid else 1-(1-p)**(n+1)
        m=1
        while 1-(1-p)**m < target:
            m+=1
        prior=1-(1-p)**(m-1)
        reached=1-(1-p)**m
        task.ask(f"Eine zweite Kontrolle stoppt beim ersten Fehler. Bestimmen Sie den kleinsten Stichprobenumfang, für den die Wahrscheinlichkeit eines Fundes mindestens {target} beträgt. Weisen Sie die Minimalität nach.",5,
                 "Kein Fund in m Versuchen hat die Wahrscheinlichkeit (1−p) hoch m. Sie sinkt mit jedem zusätzlichen Versuch. Vergleiche zwei benachbarte Stichprobengrößen.",
                 rf"P(\text{{Fund bis }}m)=1-(1-{L(p)})^m\quad P(\text{{Fund bis }}{m-1})=1-(1-{L(p)})^{{{m-1}}}\approx {float(100*prior):.3f}\%\quad P(\text{{Fund bis }}{m})=1-(1-{L(p)})^{{{m}}}\approx {float(100*reached):.3f}\%\quad m_{{min}}={m}")
    task.figures.append((True,go.Bar(x=list(range(int(n)+1)),y=[float(s.binomial(n,k)*p**k*(1-p)**(n-k)) for k in range(int(n)+1)],marker_color=["#65E6C6" if k<=1 else "#FFBF69" for k in range(int(n)+1)],name="Fehlerzahl")))
    task.axis_titles=("Fehler in der Stichprobe","Wahrscheinlichkeit")
    return task


# Einträge verbinden Themen im Inhaltsverzeichnis mit ihren eigenen Transferfällen.
FAMILIEN = {
    "1.18": ("Rechteck unter einer Parabel","Durchfahrt unter einem Torbogen",bogen),
    "1.11": ("Extremstelle der Steigung","Entwurf eines Höhenprofils",rampe),
    "2.5": ("Lichtstrahl und Ebene","Schatten auf einer begrenzten Wand",schatten),
    "2.3": ("Seitenebene einer Pyramide","Eine Pyramide in zwei gleich große Volumina teilen",pyramide),
    "3.4": ("Fairen Einsatz bestimmen","Auszahlen oder weiterspielen?",spiel),
    "3.5": ("Annahmewahrscheinlichkeit berechnen","Zwei Prüfregeln für eine Lieferung",kontrolle),
}


def generate(topic,mode,seed):
    rng=Random(seed)
    aid=mode==AID
    a,b=(s.Integer(rng.randint(2,8 if aid else 4)) for _ in range(2))
    for unit,(regular,transfer,model) in FAMILIEN.items():
        if topic in (regular,transfer):
            if model is kontrolle and not aid:
                b=s.Integer(2)
            task = model(a,b,topic==transfer,aid)
            if topic == transfer and rng.randrange(3) == 0:
                from perspektivwechsel import transferfrage
                transferfrage(task,unit,a,b,rng.choice([0,1]))
            return task
    raise ValueError(topic)
