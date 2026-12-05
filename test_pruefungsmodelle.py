import pytest
import sympy as s
from streamlit.testing.v1 import AppTest
from geometry import AID,FREE
from pruefungsmodelle import FAMILIEN,generate,bogen,kontrolle,schatten
from vertiefung import TRANSFERAUSWAHL

@pytest.mark.parametrize("unit",FAMILIEN)
@pytest.mark.parametrize("mode",[AID,FREE])
def test_paths(unit,mode):
    reg,transfer,_=FAMILIEN[unit]
    for seed in range(10):
        ex=generate(reg,mode,seed)
        case=generate(transfer,mode,seed)
        assert len(case.parts)>len(ex.parts)
        assert all(m>0 and why and eq for _,m,why,eq in case.parts)
        assert case.visual or case.figures

@pytest.mark.parametrize("a,b",[(2,7),(8,2),(4,2)])
def test_computed_results(a,b):
    a,b=map(s.Integer,(a,b))
    arch=bogen(a,b,True,True)
    _, data=arch.figures[-1]
    x=data.x[2]
    assert 3*float(b)*(1-x*x/(4*float(a)**2))==pytest.approx(data.y[2])
    ray=schatten(a,b,True,True)
    x,y,z=ray.visual.objects[-1][1][0]
    assert x==a and x==2*y and z==b-y
    check=kontrolle(a,b,True,True)
    m=int(check.parts[-1][-1].split('=')[-1])
    assert (1-1/b)**m<=s.Rational(1,20)<(1-1/b)**(m-1)

def test_transfer_selector():
    app=AppTest.from_file("app.py",default_timeout=15).run()
    app.radio(key="page").set_value("Transferaufgaben").run()
    for group, topics in TRANSFERAUSWAHL.items():
        app.selectbox(key="transfer_group").select(group).run()
        for topic in topics[1:]:
            app.selectbox(key=f"transferfall:{group}").select(topic).run()
            assert not app.exception
            assert not any(h.value=="Lösungsweg" for h in app.subheader)
            next(b for b in app.button if b.label=="Lösung anzeigen").click().run()
            assert not app.exception and any(h.value=="Lösungsweg" for h in app.subheader)
