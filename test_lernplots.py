import numpy as np
import pytest
import sympy as s
from lernplots import Area, Binomial, Lot, Normal
from oberstufe import X, analysis, statistics
from geometry import FREE
from aufgabenarten import build


def test_signed_area():
    area = Area(X, 2 * X, 0, (-3, 0, 3))
    signed = area.figure(False, True)
    absolute = area.figure(True, True)
    assert signed.layout.title.text.endswith("= 0")
    assert absolute.layout.title.text.endswith("= 18")
    assert [a.text for a in signed.layout.annotations] == ["−", "+"]
    assert [a.text for a in absolute.layout.annotations] == ["+", "+"]
    assert area.figure(False, False).layout.title.text is None


def test_two_graphs():
    task = analysis("Fläche zwischen Graphen", FREE, 42)
    graph = task.visual.figure(True, True)
    assert graph.data[0].y[-1] == graph.data[-1].y[0]
    assert graph.layout.title.text.endswith(
        str(s.integrate(task.visual.f - task.visual.g, (X, *task.visual.cuts)))
    )


def test_lot_geometry():
    p, a, u, t = Lot([2, 4, 3], [1, -1, 1], [2, 2, 1]).coordinates()
    f = a + t * u
    assert (p - f) @ u == pytest.approx(0)
    assert np.linalg.norm(p - f) < np.linalg.norm(p - (f + u))


def test_marked_probabilities():
    chart = Binomial(8, 0.4, 0, 4).figure(True)
    selected, other = chart.data
    assert list(selected.x) == list(range(5))
    assert sum(selected.y) + sum(other.y) == pytest.approx(100)
    assert f"{sum(selected.y):.2f}" in chart.layout.title.text
    normal = statistics("Intervallwahrscheinlichkeit", FREE, 1).visual
    area = normal.figure(True).data[0]
    assert (area.x[0], area.x[-1]) == (normal.low, normal.high)
    pct = np.sum((area.y[:-1] + area.y[1:]) * np.diff(area.x) / 2)
    assert (
        abs(
            pct
            - float(normal.figure(True).layout.title.text.split(" = ")[1].split()[0])
        )
        < 0.02
    )


@pytest.mark.parametrize("unit", ["1.23", "2.9", "3.5", "3.6", "3.9"])
def test_inverse_avoids_showing_unknowns(unit):
    assert build(unit, FREE, 0).visual is not None
    inverse=build(unit, FREE, 1)
    if unit=="2.9":
        assert inverse.visual.parameter(False)==1
        assert inverse.visual.parameter(True)==inverse.visual.answer
    else:
        assert inverse.visual_after_solution
