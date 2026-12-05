import pytest
import sympy as sp
from streamlit.testing.v1 import AppTest

from aufgabenserien import TITEL, build, rad, speicher, wagen
from geometry import AID, FREE


@pytest.mark.parametrize("a", range(2, 9))
@pytest.mark.parametrize("b", range(2, 9))
@pytest.mark.parametrize("delta", [-1, 1])
def test_ergebnisse(a, b, delta):
    a, b = sp.Integer(a), sp.Integer(b)
    solar = speicher(a, b, delta)
    t = sp.Symbol("t")
    geladen = sp.integrate(a*(b-t), (t, 0, b))
    entladen = sp.integrate(a*(b-t), (t, b, 2*b))
    ende = min(a*b+geladen, a*b+geladen+delta)+entladen
    assert solar.parts[-1][-1].endswith(f"={ende}"+r"\,\mathrm{kWh}")
    fahrt = wagen(a, b, 0 if delta < 0 else b)
    quadrat = (t-a)**2+(t-2*b-a)**2
    zeit, = sp.solve(sp.diff(quadrat,t),t)
    assert zeit == a+b and sp.diff(quadrat,t,2)>0
    assert sp.latex(sp.sqrt(quadrat.subs(t,zeit))) in fahrt.parts[2][-1]
    assert ("freigegeben" in fahrt.parts[-1][2]) == (delta < 0)
    spiel = rad(a, b, delta)
    auszahlungen = [a*b*b if i==j==0 else 0 for i in range(b) for j in range(b)]
    netto = sum(auszahlungen)/b**2-(a+delta)
    assert spiel.parts[-1][-1].endswith(f"={netto}"+r"\,\text{€}")


@pytest.mark.parametrize("mode", [FREE, AID])
@pytest.mark.parametrize("title", TITEL.values())
def test_varianten(title, mode):
    tasks = [build(title, mode, seed) for seed in range(10)]
    assert len({task.given for task in tasks}) > 1
    assert all(len(task.parts)==4 and all(mark and why and eq for _,mark,why,eq in task.parts) for task in tasks)


def test_navigation_reveal_and_regenerate():
    app = AppTest.from_file("app.py",default_timeout=15).run()
    app.radio(key="page").set_value("Mehrteilige Aufgaben").run()
    for group in TITEL:
        app.selectbox(key="serie_group").select(group).run()
        assert not app.exception
        assert any("**d)" in m.value for m in app.markdown)
        next(b for b in app.button if b.label=="Lösung anzeigen").click().run()
        assert not app.exception and any(h.value=="Lösungsweg" for h in app.subheader)
        next(b for b in app.button if b.label=="Neue Aufgabe").click().run()
        assert not app.exception and all(h.value!="Lösungsweg" for h in app.subheader)
