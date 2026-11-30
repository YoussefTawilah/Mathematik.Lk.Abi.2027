from pathlib import Path
import numpy as np
import pytest
import sympy as s
from streamlit.testing.v1 import AppTest
from curriculum import PLAN, BASE, location
from catalog import ACTIVE
from basics import chart
from circles import circle_plot, IDEAS as CIRCLE
from geometry import FREE, AID
from practice import make, ANGLE
from transfer import (
    generate_exam,
    section_exam,
    distance_exam,
    equal_distance,
    family,
    new_seed,
    NEW,
)


def test_outline_and_legacy():
    assert [len(units) for units in PLAN.values()] == [14, 5, 4]
    assert location(ACTIVE)[1] == "Abstände berechnen"
    assert location("Tangenten durch äußeren Punkt") == location(
        "Tangente im Berührpunkt"
    )
    assert location("Kreistangenten") == location("Tangente im Berührpunkt")
    seed = new_seed()
    sequence = []
    for _ in range(4):
        sequence.append(family(seed))
        seed = new_seed(seed)
    assert set(sequence) == {0, 1, 2, 3}
    assert family(40) == 0 and family(41) == 1


LEAVES = [
    leaf for units in PLAN.values() for leaves in units.values() for leaf in leaves
]


@pytest.mark.parametrize("topic", [t for t in LEAVES if t != ACTIVE])
@pytest.mark.parametrize("mode", [FREE, AID])
def test_leaf_figures(topic, mode):
    variants = set()
    for seed in (NEW + 101, NEW + 102, NEW + 103, NEW + 104):
        ex = make(topic, mode, seed)
        variants.add((ex.given, str(ex.parts)))
        assert ex.parts and all(be > 0 and steps for _, be, steps in ex.parts)
        planar = BASE.get(topic, topic) in CIRCLE
        for reveal in (False, True):
            fig = circle_plot(ex, reveal) if planar else chart(ex, reveal)
            hidden = {name for name, path, hide in ex.traces if hide}
            assert reveal or hidden.isdisjoint(t.name for t in fig.data)
            for name, path, hide in ex.traces:
                if hide and not reveal:
                    continue
                expected = np.asarray([tuple(map(float, p)) for p in path])
                assert np.isfinite(expected).all()
                trace = next(t for t in fig.data if t.name == name)
                actual = np.column_stack(
                    (trace.x, trace.y) if planar else (trace.x, trace.y, trace.z)
                )
                np.testing.assert_allclose(actual, expected)
        if topic in ANGLE:
            visible = [k for k, p, h in ex.traces if not h]
            assert sum(k.startswith("Ebene") for k in visible) == ANGLE.index(topic)
        if topic.startswith("Tangente"):
            assert sum(k.startswith("Berührpunkt") for k, p, h in ex.traces) == (
                1 if topic == "Tangente im Berührpunkt" else 2
            )
    assert len(variants) > 1


@pytest.mark.parametrize("seed", range(36))
def test_transfer_solutions(seed):
    ex = section_exam(AID, seed)
    paths = {k: p for k, p, h in ex.traces}
    a, b, c, _ = paths["Grundfläche"]
    top = paths["Seitenkanten"][1]
    _, _, f, _ = paths["Minimum"]
    t = s.symbols("t", real=True)
    q = c + t * (top - c)
    sq = (b - a).cross(q - a).dot((b - a).cross(q - a)) / 4
    opt = s.solve(s.diff(sq, t), t)
    assert (
        len(opt) == 1
        and 0 < opt[0] < 1
        and s.diff(sq, t, 2) > 0
        and q.subs(t, opt[0]) == f
    )
    sol = " ".join(step for _, _, ls in ex.parts for step in ls)
    assert str(s.sqrt(sq.subs(t, opt[0]))) + " FE" in sol
    for mode in (FREE, AID):
        ex = distance_exam(mode, seed)
        paths = {k: p for k, p, h in ex.traces}
        if mode == FREE:
            plane = s.Plane(*[s.Point3D(*p) for p in paths["Ebene (E)"][:3]])
            p, q = paths["P"][0], paths["Q"][0]
            assert p != q and plane.distance(s.Point3D(*p)) == plane.distance(
                s.Point3D(*q)
            )
        else:
            a, b, c, _ = paths["Dachdreieck"]
            h = paths["Durchstoßpunkt"][0]
            bc = s.Matrix.hstack(b - a, c - a).gauss_jordan_solve(h - a)[0]
            assert all(k >= 0 for k in bc) and sum(bc) > 1
            normal = (b - a).cross(c - a)
            assert normal.dot(h - a) == 0
            d = [abs(normal.dot(p - a)) / normal.norm() for p in paths["Intervall"]]
            assert d[0] == d[1] and d[0] > 0
        assert sum(be for _, be, _ in ex.parts) == (5 if mode == FREE else 20)
        ex = equal_distance(mode, seed)
        paths = {k: p for k, p, h in ex.traces}
        e, g = [
            s.Plane(*[s.Point3D(*p) for p in paths[key][:3]])
            for key in ("Ebene (E)", "Ebene (H)")
        ]
        p = paths["P"][0]
        assert s.simplify(e.distance(s.Point3D(*p)) - g.distance(s.Point3D(*p))) == 0
        for plane, key in [(e, "Lot nach E"), (g, "Lot nach H")]:
            drawn = paths[key][1]
            assert plane.projection(s.Point3D(*p)) == s.Point3D(*drawn)
        a, b = paths["Strecke"]
        assert s.Segment3D(s.Point3D(*a), s.Point3D(*b)).contains(s.Point3D(*p))


def test_four_exam_formats():
    for mode in (FREE, AID):
        app = AppTest.from_file(str(Path(__file__).with_name("app.py"))).run()
        app.sidebar.selectbox[0].select("Prüfungstraining").run()
        app.radio(key="mode").set_value(mode).run()
        seen = set()
        for _ in range(4):
            seed = app.session_state["basics_sessions"][("Prüfungstraining", mode)][0]
            seen.add(family(seed))
            ex = generate_exam(mode, seed)
            assert sum(be for _, be, _ in ex.parts) == (5 if mode == FREE else 20)
            next(b for b in app.button if b.label == "Lösung anzeigen").click().run()
            assert not app.exception and any(
                x.value == "Lösungsweg" for x in app.subheader
            )
            next(b for b in app.button if b.label == "Neue Aufgabe").click().run()
            assert not app.exception and not any(
                x.value == "Lösungsweg" for x in app.subheader
            )
        assert seen == set(range(4))


@pytest.mark.parametrize("seed", range(12))
def test_family_parameter(seed):
    from practice import plane_family

    ex = plane_family(AID, seed)
    paths = {k: p for k, p, h in ex.traces}
    solution = next(k for k in paths if k.startswith("Ebene (Lösung"))
    from sympy.geometry import Plane, Point3D

    plane = Plane(*[Point3D(*p) for p in paths[solution][:3]])
    a, b = paths["g"]
    foot = paths["Lot"][1]
    assert s.simplify(s.Matrix(plane.normal_vector).dot(b - a)) == 0
    assert s.simplify(plane.distance(Point3D(*a))) > 0
    assert all(
        s.simplify(x - y) == 0
        for x, y in zip(plane.projection(Point3D(*paths["Lot"][0])), foot)
    )


@pytest.mark.parametrize(
    "legacy", ["Kreistangenten", "Schnittwinkel", "Gerade und Ebene"]
)
def test_old_saved_tasks(legacy, tmp_path, monkeypatch):
    from errors import save
    from extensions import additional
    from space import spatial
    from circles import circles
    from learning_ui import math_text

    monkeypatch.setenv("MATHEABI_LOCAL_TRACKER", "1")
    monkeypatch.setenv("MATHEABI_DATA", str(tmp_path))
    seed = 101
    save(legacy, AID, seed, "Ansatz", "")
    app = AppTest.from_file(str(Path(__file__).with_name("app.py"))).run()
    app.sidebar.selectbox[0].select("Fehler-Tracker").run()
    next(b for b in app.button if b.label == "Aufgabe erneut lösen").click().run()
    old = (
        circles
        if legacy == "Kreistangenten"
        else additional
        if legacy == "Gerade und Ebene"
        else spatial
    )(legacy, AID, seed)
    assert not app.exception and any(
        t.value == math_text(old.given) for t in app.markdown
    )
