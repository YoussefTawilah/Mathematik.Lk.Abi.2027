import numpy as np
import pytest
from sympy import Matrix

from geometry import AID, FREE, generate
from figure import diagram


@pytest.mark.parametrize("mode", [FREE, AID])
@pytest.mark.parametrize("seed", range(120))
def test_projection(mode, seed):
    task = generate(mode, seed)
    n, p, f = task.n, task.p, task.foot
    assert n.dot(n) > 0 and n.dot(f) == task.k
    assert (p-f).cross(n) == Matrix.zeros(3, 1)
    assert task.distance == abs(n.dot(p) - task.k) / n.norm()
    assert task.distance > 0
    if mode == FREE:
        assert task.distance.is_Integer and all(x.is_Integer for x in f)
    else:
        assert any(not x.is_Integer for x in f)


@pytest.mark.parametrize("mode", [FREE, AID])
def test_drawing(mode):
    task = generate(mode, 71)
    shown = diagram(task, True)
    hidden = diagram(task, False)
    assert [trace.name for trace in hidden.data] == ["Ebene E", "Punkt P"]
    mesh, point, line, foot = shown.data
    for corner in zip(mesh.x, mesh.y, mesh.z):
        assert float(task.n.dot(Matrix(corner))) == pytest.approx(float(task.k))
    for trace, vector in [(point, task.p), (foot, task.foot)]:
        np.testing.assert_allclose([trace.x[0], trace.y[0], trace.z[0]],
                                   np.asarray(vector, dtype=float).ravel())
    assert len(line.x) == 2
