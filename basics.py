"""Übungen zu den Grundlagen und zur Parameterform einer Geraden."""
from dataclasses import dataclass
from random import Random
import sympy as s
import plotly.graph_objects as go
from geometry import FREE, AID
from surfaces import surface, COLORS

V = s.ImmutableMatrix
O = V([0, 0, 0])
TOPICS = {
    "Punkte und Körper im Raum": "Bei einer achsenparallelen Kiste ändert sich entlang jeder Kante genau eine Koordinate. Gegenüberliegende Ecken unterscheiden sich in allen drei Koordinaten.",
    "Vektoren und Verschiebungen": "Ein Punkt bezeichnet einen Ort. Ein Vektor beschreibt eine Verschiebung. Subtrahierst du den Startpunkt vom Zielpunkt, erhältst du die Verschiebung. Sie lässt sich an jedem anderen Startpunkt antragen.",
    "Vektorrechnung und Längen": "Ein Verbindungsvektor enthält die drei gerichteten Koordinatenänderungen. Mit dem Satz des Pythagoras erhältst du aus ihnen die räumliche Länge. Division durch die Länge liefert einen Einheitsvektor.",
    "Lineare Abhängigkeit": "Zwei Vektoren mit verschiedenen Richtungen spannen eine Ebene auf. Ein dritter Vektor macht die drei genau dann linear abhängig, wenn er sich aus den ersten beiden kombinieren lässt.",
    "Lineare Gleichungssysteme": "Drei Koordinatengleichungen beschreiben drei Bedingungen. Beim Eliminieren kannst du eine Zeile durch die Summe dieser Zeile mit einem Vielfachen einer anderen ersetzen. Die gemeinsame Lösungsmenge bleibt dabei erhalten.",
    "Skalarprodukt": "Multipliziere jeweils die entsprechenden Komponenten und addiere die Produkte. Bei zwei von null verschiedenen Vektoren verrät das Vorzeichen, ob ihr Winkel spitz, recht oder stumpf ist.",
    "Vektorprodukt": "Das Kreuzprodukt zweier unabhängiger Vektoren steht senkrecht auf beiden. Sein Betrag entspricht der Fläche ihres Parallelogramms. Für die Dreiecksfläche halbierst du diesen Betrag.",
    "Geraden darstellen": "Der Stützvektor führt zu einem Punkt der Geraden. Mit dem Parameter vervielfachst du den Richtungsvektor. Bei einer Punktprobe muss derselbe Parameter alle drei Koordinaten erfüllen.",
}


def pt(p):
    return "(" + " | ".join(str(x) for x in p) + ")"


@dataclass
class Exercise:
    given: str
    parts: list  # (Auftrag, BE, Lösungsschritte)
    traces: list  # (Beschriftung, Punkte in Reihenfolge, erst nach Aufdecken)


def exercise(topic, mode, seed):
    if mode not in (FREE, AID):
        raise ValueError(mode)
    rng = Random(seed)
    aided = mode == AID
    bound = 7 if aided else 3
    a = V([rng.randint(-bound, bound) for _ in range(3)])
    sign = rng.choice((-1, 1))
    u = V([1, rng.choice((-2,-1,1,2)), sign])
    v = V([0, 1, rng.choice((-2,-1,1,2))])
    b, c = a+u, a+v
    k = rng.choice((2,3,4)) if aided else 2
    given = f"A{pt(a)}, B{pt(b)}, C{pt(c)}"
    traces = [("A", [a], False), ("B", [b], False), ("C", [c], False)]
    if topic == "Punkte und Körper im Raum":
        edges = [V([rng.randint(1,bound+1) if j==i else 0 for j in range(3)]) for i in range(3)]
        x,y,z = edges
        d = a+x+y+z
        given = f"Ein achsenparalleler Quader besitzt die Ecke A{pt(a)}. Ihre drei Nachbarecken sind B{pt(a+x)}, C{pt(a+y)} und D{pt(a+z)}."
        parts = [("Bestimmen Sie die gegenüberliegende Ecke G und begründen Sie Ihren Ansatz.",3,
                  [f"Die drei Kantenverschiebungen sind {pt(x)}, {pt(y)} und {pt(z)} (1 BE).",
                   f"Jede ändert eine andere Koordinate. Zusammen führen sie von A nach G (1 BE). Addition zu A ergibt G{pt(d)} (1 BE)."])]
        traces = [(label,[a,a+edge],False) for label,edge in zip(("AB","AC","AD"),edges)]
        traces.append(("G",[d],True))
        if aided:
            parts.append(("Berechnen Sie die Länge der Raumdiagonale AG.",2,
                          [f"Die Differenz G − A ist {pt(d-a)} (1 BE). Ihr Betrag ist √{(d-a).dot(d-a)} = {s.sstr((d-a).norm())} LE (1 BE)."]))
            traces.append(("AG",[a,d],True))
    elif topic == "Vektoren und Verschiebungen":
        dest = c+k*u if aided else c+u
        factor = k if aided else 1
        parts = [("Berechnen Sie den Vektor von A nach B.",2,[f"Ziel minus Start (1 BE): B − A = {pt(u)} (1 BE)."]),
                 (f"Bestimmen Sie den Endpunkt einer Verschiebung von C um {factor} · AB (AB als Vektor).",2,
                  [f"Die Verschiebung beträgt {pt(factor*u)} (1 BE). Addition zu C ergibt {pt(dest)} (1 BE)."])]
        traces += [("AB",[a,b],False),("Verschiebung ab C",[c,dest],True)]
    elif topic == "Vektorrechnung und Längen":
        b = a+k*u if aided else b
        w = b-a
        given = f"A{pt(a)}, B{pt(b)}"
        traces = [("Strecke AB",[a,b],False)]
        parts = [("Berechnen Sie den Verbindungsvektor und die Länge von AB.",3,
                  [f"B − A = {pt(w)} (1 BE). Die Summe der Komponentenquadrate ist {w.dot(w)} (1 BE). Die Länge beträgt {w.norm()} LE (1 BE)."])]
        if aided:
            parts.append(("Bestimmen Sie den Punkt auf AB, der von A genau eine Längeneinheit entfernt ist.",2,
                          [f"Teile den Vektor durch seinen Betrag: {pt(w/w.norm())} (1 BE). Addiere ihn zu A: {pt(a+w/w.norm())} (1 BE)."]))
            traces.append(("Einheitsschritt",[a,a+w/w.norm()],True))
    elif topic == "Lineare Abhängigkeit":
        h = rng.choice((-2,-1,1,2))
        offset = rng.choice((0,1)) if aided else 0
        w = k*u+h*v+V([0,0,offset])
        given = f"u = {pt(u)}, v = {pt(v)}, w = {pt(w)}."
        conclusion = "Die Darstellung stimmt, also sind die drei Vektoren abhängig." if not offset else "Die dritte Gleichung widerspricht dem Ansatz. Da u und v unabhängig sind, sind alle drei unabhängig."
        parts = [("Untersuchen Sie die drei Vektoren auf lineare Abhängigkeit. Begründen Sie Ihre Entscheidung.",4,
                  ["u und v sind keine Vielfachen. Prüfe daher w = r·u + t·v (1 BE).",
                   f"Die erste Koordinate liefert r = {k}. Die zweite liefert t = {h} (1 BE).",
                   f"Vergleich der dritten Koordinaten: erwartet {(k*u+h*v)[2]}, gegeben {w[2]} (1 BE). {conclusion} (1 BE)."])]
        traces = [(label,[O,end],False) for label,end in [('u',u),('v',v),('w',w)]]
        traces.append(("Linearkombination",[O,k*u,k*u+h*v],True))
    elif topic == "Lineare Gleichungssysteme":
        # Each displayed row is an equation. Eliminating row multiples recovers I.
        t = rng.choice((-2,-1,1,2))
        m = s.Matrix([[1,t,0],[0,1,sign],[0,0,1]])
        if aided:
            m[2,:] += k*m[1,:]
        rhs = m*a
        symbols = V(s.symbols("x y z"))
        given = "  \n".join(f"({i+1})  {s.sstr((m*symbols)[i])} = {rhs[i]}" for i in range(3))
        sol = m.inv()*rhs
        first = f"Ziehe das {k}-Fache der zweiten Zeile von der dritten ab. " if aided else "Aus der dritten Zeile folgt direkt: "
        parts = [("Berechnen Sie die gemeinsame Lösung und begründen Sie ihre Eindeutigkeit.",4,
                  [first+f"z = {sol[2]} (1 BE).", f"Setze z in (2) ein: y = {sol[1]} (1 BE). Setze y in (1) ein: x = {sol[0]} (1 BE).",
                   "Jede Variable ist durch einen Rückwärtsschritt eindeutig festgelegt (1 BE)."])]
        traces = [("Lösung",[V(sol)],True)]
        # Show each equation as its plane in the coordinate system.
        for i in range(3):
            normal = V(m.row(i).T)
            center = normal*rhs[i]/normal.dot(normal)
            dirs = m.row(i).nullspace()
            vertices = [center+12*(j*dirs[0]+l*dirs[1]) for j,l in [(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]]
            traces.append((f"Ebene ({i+1})",vertices,False))
    elif topic == "Skalarprodukt":
        w = v if aided else V([u[1],-1,0])
        if not aided and rng.choice((True,False)):
            w += V([sign,0,0])
        dot = u.dot(w)
        angle = s.acos(dot/(u.norm()*w.norm()))*180/s.pi
        kind = "spitz" if dot>0 else "stumpf" if dot<0 else "recht"
        given = f"u = {pt(u)}, v = {pt(w)}."
        parts = [("Berechnen Sie das Skalarprodukt und begründen Sie die Art des Winkels.",3,
                  [f"Komponentenweise Produkte: {pt(V([x*y for x,y in zip(u,w)]))} (1 BE). Summe: {dot} (1 BE). Aus dem Vorzeichen folgt: Der Winkel ist {kind} (1 BE)."])]
        if aided:
            parts.append(("Berechnen Sie den Winkel auf ein Zehntelgrad.",2,
                          [f"cos(α) = {s.sstr(dot/(u.norm()*w.norm()))} (1 BE). Mit dem Arkuskosinus folgt α ≈ {float(angle):.1f}° (1 BE)."]))
        traces = [(name,[O,w_],False) for name,w_ in [('u',u),('v',w)]]
    elif topic == "Vektorprodukt":
        n = u.cross(v)
        parts = [("Bestimmen Sie einen Normalenvektor des Dreiecks ABC und zeigen Sie seine Orthogonalität.",4,
                  [f"AB = {pt(u)}, AC = {pt(v)} (1 BE). Das Kreuzprodukt liefert n = {pt(n)} (1 BE).",
                   f"n · AB = {n.dot(u)} und n · AC = {n.dot(v)} (je 1 BE)."])]
        if aided:
            parts.append(("Berechnen Sie den Flächeninhalt des Dreiecks.",2,[f"Das Parallelogramm hat den Flächeninhalt |n| = {n.norm()} (1 BE). Das Dreieck nimmt die Hälfte ein: {n.norm()/2} FE (1 BE)."]))
        traces += [("Dreieck",[a,b,c,a],False),("Normale ab A",[a,a+n],True)]
    elif topic == "Geraden darstellen":
        q = a+k*u + V([0,0,rng.choice((0,1))])
        given = f"A{pt(a)}, B{pt(b)}, Q{pt(q)}."
        parts = [("Bestimmen Sie eine Parametergleichung der Geraden durch A und B.",2,
                  [f"A liefert den Stützvektor (1 BE). B − A liefert die Richtung: X = {pt(a)} + t · {pt(u)}, t ∈ ℝ (1 BE)."]),
                 ("Untersuchen Sie, ob Q auf dieser Geraden liegt.",3,
                  [f"Aus der ersten Koordinate folgt t = {k} (1 BE). Einsetzen ergibt {pt(a+k*u)} (1 BE).",
                   ("Alle drei Koordinaten stimmen. Q liegt auf der Geraden." if q==a+k*u else "Die dritte Koordinate weicht ab. Q liegt außerhalb der Geraden.")+" (1 BE)."])]
        traces = [("A",[a],False),("B",[b],False),("Q",[q],False),("Gerade g",[a-2*u,a+(k+1)*u],True)]
        if aided:
            parts.append(("Bestimmen Sie den zweiten Geradenpunkt, der von A genauso weit entfernt ist wie B.",2,
                          [f"Zur Gegenrichtung gehört t = −1 (1 BE). A − u = {pt(a-u)} (1 BE)."]))
            traces.append(("Gegenpunkt",[a-u],True))
    else:
        raise KeyError(topic)
    return Exercise(given, parts, traces)


def chart(ex, reveal):
    fig = go.Figure()
    for name, path, hidden in ex.traces:
        if hidden and not reveal:
            continue
        x,y,z = zip(*[tuple(map(float,p)) for p in path])
        fig.add_scatter3d(x=x,y=y,z=z,name=name,
                          mode="markers" if len(path)==1 else "lines+markers",
                          marker=dict(size=4),line=dict(width=5))
        if name.startswith("Ebene ("):
            color=COLORS[sum(t.type=="mesh3d" for t in fig.data) % len(COLORS)]
            fig.add_trace(surface(path[:4],[[0,1,2,3]],name,[color]))
    paths = {name: path for name,path,hidden in ex.traces if not hidden or reveal}
    if all(name in paths for name in ("AB","AC","AD")):
        a=paths["AB"][0]
        u,v,w=(paths[name][1]-a for name in ("AB","AC","AD"))
        vertices=[a,a+u,a+u+v,a+v,a+w,a+u+w,a+u+v+w,a+v+w]
        faces=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
        fig.add_trace(surface(vertices,faces,"Quaderflächen"))
    base = paths.get("Grundfläche", paths.get("Boden"))
    sides = paths.get("Seitenkanten", paths.get("Kanten"))
    if base is not None and sides is not None:
        a,b,c = base[:3]
        tip = sides[1]
        fig.add_trace(surface([a,b,c,tip],[[0,1,2],[0,1,3],[0,2,3],[1,2,3]],"Pyramidenflächen"))
    fig.update_layout(height=430,scene=dict(aspectmode="data"),legend=dict(orientation="h"),
                      margin=dict(l=0,r=0,t=10,b=0))
    return fig
