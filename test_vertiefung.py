import pytest
import sympy as sp
from streamlit.testing.v1 import AppTest
from vertiefung import FACH, TRANSFER, UEBUNGEN, build, line_task, rate_task, signal_task
from geometry import AID, FREE


@pytest.mark.parametrize("topic", [*TRANSFER.values(), *UEBUNGEN.values()])
@pytest.mark.parametrize("mode", [AID, FREE])
def test_generated_lessons(topic, mode):
    prompts = set()
    for seed in range(12):
        task = build(topic, mode, seed)
        prompts.add((task.given,str(task.parts)))
        assert all(marks > 0 and why and formula for _,marks,why,formula in task.parts)
    assert len(prompts) > 1


@pytest.mark.parametrize("offset", [-1, 1])
def test_transfer_results(offset):
    a,b = map(sp.Integer,(4,3))
    tank = rate_task(a,b,True,offset)
    t = sp.Symbol("t")
    stock = a*b + sp.integrate(a*(b-t),(t,0,t))
    assert str(stock.subs(t,b)) in tank.parts[1][-1]
    pipe = line_task(a,b,True,offset)
    p,anchor,u,foot = pipe.visual.coordinates()
    assert foot == float(a)
    closest = min(a,a+offset)
    distance = sp.sqrt((closest-a-1)**2+(closest-a+1)**2+b*b)
    assert sp.latex(distance) in pipe.parts[-1][-1]
    warning = signal_task(a,b,True,offset)
    posterior = (3*a/(4*a+12*b)) / ((3*a+2*b)/(4*a+12*b))
    assert warning.parts[-1][-1].endswith(sp.latex(posterior))


def test_pages():
    app = AppTest.from_file("app.py",default_timeout=15).run()
    app.radio(key="page").set_value("Transferaufgaben").run()
    for group in FACH:
        app.selectbox(key="transfer_group").select(group).run()
        assert not app.exception
        next(b for b in app.button if b.label=="Lösung anzeigen").click().run()
        assert not app.exception and any(s.value=="Lösungsweg" for s in app.subheader)
    app.radio(key="page").set_value("Lernplan").run()
    assert not app.exception and len(app.expander)>=8
