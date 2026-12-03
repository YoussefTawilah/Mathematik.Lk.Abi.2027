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
def test_drawing(mode, monkeypatch):
    task = generate(mode, 71)
    shown = diagram(task, True)
    hidden = diagram(task, False)
    assert {"Lotstrecke","Lotfuß F","Abstand","Rechter Winkel"}.isdisjoint(t.name for t in hidden.data)
    traces={t.name:t for t in shown.data}
    mesh,point,line,foot=[traces[k] for k in ("Ebene E","Punkt P","Lotstrecke","Lotfuß F")]
    assert mesh.opacity==1 and foot.marker.size>=8 and point.marker.size>=8
    assert foot.text==("F",) and point.text==("P",)
    from figure import display_plane
    import view3d
    data = {}
    monkeypatch.setattr(view3d, "orbit_canvas", lambda **kwargs: data.update(kwargs))
    display_plane(shown, "projection")
    assert data["revision"] == "projection"
    assert any(trace.get("polygons") for trace in data["traces"])
    assert any(trace["name"].startswith("d = ") for trace in data["traces"])
    assert not any(trace.name.startswith("d = ") for trace in hidden.data)
    corner=traces["Rechter Winkel"]
    sides=np.diff(np.column_stack((corner.x,corner.y,corner.z)),axis=0)
    assert sides[0]@sides[1]==pytest.approx(0,abs=1e-8)
    for corner in zip(mesh.x, mesh.y, mesh.z):
        assert float(task.n.dot(Matrix(corner))) == pytest.approx(float(task.k))
    for trace, vector in [(point, task.p), (foot, task.foot)]:
        np.testing.assert_allclose([trace.x[0], trace.y[0], trace.z[0]],
                                   np.asarray(vector, dtype=float).ravel())
    assert len(line.x) == 2


def test_fixed_mobile_graph(monkeypatch):
    from plot_style import fixed_chart
    from oberstufe import analysis
    import plot_style
    task=analysis("Grenzwert im Unendlichen",FREE,71)
    seen={}
    monkeypatch.setattr(plot_style.st,"plotly_chart",lambda fig,**kwargs:seen.update(kwargs))
    fig=task.plot(True)
    fixed_chart(fig,"mobile")
    assert fig.layout.dragmode is False and not seen["config"]["displayModeBar"]
    for axis in (fig.layout.xaxis,fig.layout.yaxis):
        assert axis.fixedrange and not axis.autorange and axis.range[0]<0<axis.range[1]
    asymptote=next(t for t in fig.data if t.meta=="asymptote")
    assert asymptote.line.dash=="dash" and fig.layout.annotations[0].text==asymptote.name
    assert not task.plot(False).layout.annotations
