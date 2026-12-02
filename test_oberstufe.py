import numpy as np
import pytest
import sympy as s
from streamlit.testing.v1 import AppTest
from pathlib import Path
from oberstufe import PLAN, analysis, statistics
from geometry import FREE, AID
from view3d import integer_axes


@pytest.mark.parametrize(
    "group,topic",
    [(g, t) for g, units in PLAN.items() for leaves in units.values() for t in leaves],
)
@pytest.mark.parametrize("mode", [FREE, AID])
def test_generators(group, topic, mode):
    build = analysis if group == "Analysis" else statistics
    variants = set()
    for seed in range(5):
        task = build(topic, mode, seed)
        assert task.given and all(m > 0 and why for _, m, why, _ in task.parts)
        variants.add((task.given, str(task.parts)))
        for hidden, trace in task.figures:
            assert np.isfinite(np.asarray(trace.y, dtype=float)).all()
        fig = task.plot(True)
        integer_axes(fig)
        for ax in (fig.layout.xaxis, fig.layout.yaxis):
            assert (
                ax.range[0] < 0 < ax.range[1]
                and ax.dtick == int(ax.dtick)
                and ax.dtick >= 1
            )
    assert len(variants) > 1


@pytest.mark.parametrize("seed", range(20))
def test_probability_bars(seed):
    task = statistics("Erwartungswert und Streuung", FREE, seed)
    _, bars = task.figures[0]
    p = np.asarray(bars.y) / 100
    n = int(bars.x[-1])
    mean = np.dot(bars.x, p)
    assert sum(p) == pytest.approx(1)
    assert np.dot((np.asarray(bars.x) - mean) ** 2, p) == pytest.approx(
        mean * (1 - mean / n)
    )
    assert s.latex(s.Rational(mean).limit_denominator()) in task.parts[0][-1]


def test_course_workflow():
    app = AppTest.from_file(str(Path(__file__).with_name("app.py"))).run()
    for group in ("1","3"):
        app.sidebar.selectbox[0].select(group).run()
        assert not app.exception
        next(b for b in app.button if b.label == "Lösung anzeigen").click().run()
        assert not app.exception and any(h.value == "Lösungsweg" for h in app.subheader)
        next(b for b in app.button if b.label == "Neue Aufgabe").click().run()
        assert not app.exception and all(h.value != "Lösungsweg" for h in app.subheader)


@pytest.mark.parametrize("seed", range(12))
def test_derivative_solution_matches_curve(seed):
    task = analysis("Ableitungsgraph", AID, seed)
    assert [t.name for t in task.plot(False).data] == ["f"]
    deriv, f = task.plot(True).data
    assert deriv.name == "f′" and f.name == "f"
    numerically = np.gradient(f.y, f.x, edge_order=2)
    np.testing.assert_allclose(deriv.y, numerically, atol=0.005)


@pytest.mark.parametrize("seed", range(10))
def test_area_and_solid_from_drawn_function(seed):
    task = analysis("Fläche zwischen Graphen", FREE, seed)
    g, f = task.plot(True).data
    xs = np.asarray(f.x)
    heights = f.y - g.y
    assert abs(heights[0]) + abs(heights[-1]) < 1e-10
    assert np.min(heights) >= 0
    area = s.Rational(round(xs[-1]) ** 3, 6)
    assert task.parts[0][-1].endswith("=" + s.latex(area))
    assert np.sum((heights[1:] + heights[:-1]) * np.diff(xs) / 2) == pytest.approx(
        float(area), rel=1e-4
    )
    task = analysis("Rotationsvolumen", FREE, seed)
    curve = task.plot(True).data[0]
    h = s.Integer(round(curve.x[-1]))
    y0, y1 = map(lambda v: s.Integer(round(v)), (curve.y[0], curve.y[-1]))
    assert task.parts[0][-1].endswith(
        "=" + s.latex(s.pi * h * (y0**2 + y0 * y1 + y1**2) / 3)
    )


@pytest.mark.parametrize("sign", [-1, 1])
def test_space_includes_origin_and_drawn_points(monkeypatch, sign):
    import view3d
    import plotly.graph_objects as go

    data = {}
    monkeypatch.setattr(view3d, "orbit_canvas", lambda **kwargs: data.update(kwargs))
    monkeypatch.setattr(view3d.st, "caption", lambda *args: None)
    xyz = np.array([[5, 8, 2], [9, 6, 24]]) * sign
    fig = go.Figure(
        go.Scatter3d(x=xyz[:, 0], y=xyz[:, 1], z=xyz[:, 2], mode="markers", name="P")
    )
    view3d.show(fig, "test")
    center = np.array(data["center"])
    for point in [[0, 0, 0], *xyz]:
        assert np.all(abs(2 * (point - center) / data["span"]) <= 1)
