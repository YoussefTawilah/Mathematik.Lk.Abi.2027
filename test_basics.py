import math
import re
from pathlib import Path
import pytest
import sympy as s
from streamlit.testing.v1 import AppTest
from basics import TOPICS, exercise, chart, V
from geometry import FREE, AID


@pytest.mark.parametrize("topic", TOPICS)
@pytest.mark.parametrize("mode", [FREE, AID])
@pytest.mark.parametrize("seed", range(25))
def test_generated(topic, mode, seed):
    ex = exercise(topic, mode, seed)
    paths = {name: points for name, points, hidden in ex.traces}
    answers = " ".join(step for _,_,steps in ex.parts for step in steps)
    for _,points,_ in ex.traces:
        assert all(len(p)==3 and all(x.is_real for x in p) for p in points)
    if topic == "Punkte und Körper im Raum":
        a = paths["AB"][0]
        edges = [paths[label][1]-a for label in ("AB","AC","AD")]
        assert all(edges[i].dot(edges[j])==0 for i,j in [(0,1),(1,2),(0,2)])
        assert paths["G"][0] == a+edges[0]+edges[1]+edges[2]
    elif topic == "Vektoren und Verschiebungen":
        a,b = paths["AB"]
        c,d = paths["Verschiebung ab C"]
        k = int(re.search(r"um (\d+) ·",ex.parts[1][0])[1])
        assert d-c == k*(b-a)
    elif topic == "Vektorrechnung und Längen":
        a,b = paths["Strecke AB"]
        assert str(s.sqrt(sum((x-y)**2 for x,y in zip(a,b))))+" LE" in answers
        if mode == AID:
            _,q = paths["Einheitsschritt"]
            assert (q-a).norm()==1 and (q-a).dot(b-a)>0
    elif topic == "Lineare Abhängigkeit":
        rank = s.Matrix.hstack(*(paths[n][1] for n in ["u","v","w"])).rank()
        assert ("also sind die drei Vektoren abhängig" in answers) == (rank==2)
    elif topic == "Lineare Gleichungssysteme":
        point = paths["Lösung"][0]
        equations = re.findall(r"\(\d\)  (.*?) = (-?\d+)",ex.given)
        assert len(equations)==3
        symbols = s.symbols("x y z")
        expr = [s.sympify(lhs)-int(rhs) for lhs,rhs in equations]
        assert s.linsolve(expr,symbols)==s.FiniteSet(tuple(point))
    elif topic == "Skalarprodukt":
        u,v = paths["u"][1],paths["v"][1]
        assert "Summe: "+str(u.dot(v))+" " in answers
        if mode==AID:
            assert f"{math.degrees(math.atan2(float(u.cross(v).norm()),float(u.dot(v)))):.1f}°" in answers
    elif topic == "Vektorprodukt":
        a,b,c,_ = paths["Dreieck"]
        _,end = paths["Normale ab A"]
        assert (end-a).norm()>0 and (end-a).dot(b-a)==(end-a).dot(c-a)==0
        if mode==AID:
            assert str((b-a).cross(c-a).norm()/2)+" FE" in answers
    else:
        a,b,q = [paths[name][0] for name in ["A","B","Q"]]
        assert ((q-a).cross(b-a).norm()==0) == ("Q liegt auf der Geraden" in answers)
        if mode==AID:
            assert paths["Gegenpunkt"][0]==2*a-b


@pytest.mark.parametrize("topic", TOPICS)
def test_page(topic):
    app = AppTest.from_file(str(Path(__file__).with_name("app.py"))).run()
    group = "Geraden und Ebenen" if topic=="Geraden darstellen" else "Grundlagen aus Klasse 10"
    app.sidebar.selectbox[0].select(group).run()
    from curriculum import location
    app.sidebar.selectbox[1].select(location(topic)[1]).run()
    app.sidebar.radio[0].set_value(topic).run()
    for mode in (FREE,AID):
        app.main.radio[0].set_value(mode).run()
        assert not app.exception and all(h.value!="Lösungsweg" for h in app.subheader)
        next(b for b in app.button if b.label=="Lösung anzeigen").click().run()
        assert not app.exception and any(h.value=="Lösungsweg" for h in app.subheader)
        next(b for b in app.button if b.label=="Neue Aufgabe").click().run()
        assert not app.exception and all(h.value!="Lösungsweg" for h in app.subheader)
        ex = exercise(topic,mode,17)
        hidden = {name for name,_,hide in ex.traces if hide}
        assert hidden.isdisjoint(trace.name for trace in chart(ex,False).data)
