import numpy as np
import pytest
from aufgabenarten import build
from geometry import FREE
from lernplots import Lot
from raummodelle import RaumModell


@pytest.mark.parametrize("unit",[f"2.{i}" for i in range(1,15)])
@pytest.mark.parametrize("seed",range(3))
def test_spatial_before_and_after_solution(unit,seed):
    task=build(unit,FREE,seed)
    assert not task.visual_after_solution
    if isinstance(task.visual,Lot):
        assert unit=="2.9" and seed==2
        return
    model=task.visual
    assert isinstance(model,RaumModell)
    for reveal in (False,True):
        t=model.parameter(reveal)
        if not reveal and seed==1: assert t==1
        if unit in ("2.8","2.9"): continue
        fig=model.objects(t,reveal)
        assert fig.data and all(tr.type in ("scatter3d","mesh3d") for tr in fig.data)
        if unit=="2.5":
            assert np.allclose(fig.data[0].z,t)
        if unit=="2.13":
            for tr,center in zip(fig.data,[0,2*t]):
                np.testing.assert_allclose((np.array(tr.x)-center)**2+np.array(tr.y)**2,
                                           t*t+model.b**2)
