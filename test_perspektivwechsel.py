import pytest
import sympy as sp

from aufgabenarten import build as mixed
from geometry import AID,FREE
from vertiefung import TRANSFERAUSWAHL,build
from perspektivwechsel import transferfrage
from oberstufe import Task


@pytest.mark.parametrize("topic",[topic for topics in TRANSFERAUSWAHL.values() for topic in topics])
@pytest.mark.parametrize("mode",[FREE,AID])
def test_transfer_variants(topic,mode):
    lengths = {len(build(topic,mode,seed).parts) for seed in range(24)}
    assert len(lengths)==2 and max(lengths)-min(lengths)==1


@pytest.mark.parametrize("unit",["1.15","2.5","3.5"])
def test_occasional_questions_in_mixed_training(unit):
    assert {len(mixed(unit,FREE,seed).parts) for seed in range(0,60,3)}=={1,2}


def test_dependency_counterexample_for_all_parameters():
    for a in range(2,9):
        for b in range(2,9):
            p=sp.Rational(1,b)
            n=a+2
            independent=sum(sp.binomial(n,k)*p**k*(1-p)**(n-k) for k in range(2,n+1))
            task=Task("")
            transferfrage(task,"3.5",sp.Integer(a),sp.Integer(b),0)
            assert independent!=p
            assert sp.latex(independent) in task.parts[-1][-1]
