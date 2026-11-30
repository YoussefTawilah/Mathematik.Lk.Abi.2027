from pathlib import Path
import re
import sympy as s
import pytest
from streamlit.testing.v1 import AppTest
from basics import V, TOPICS
from catalog import GROUPS, ACTIVE
from geometry import FREE, AID
from circles import circles, IDEAS as CIRCLE
from space import spatial, IDEAS as SPACE, parameters
from exam import exam, shore_exam
from errors import save, entries, status


def test_catalog():
    assert {t for group in GROUPS.values() for t in group} == set(TOPICS) | set(
        SPACE
    ) | set(CIRCLE) | {ACTIVE}


def orthogonal(a, b):
    return s.simplify(a.dot(b)) == 0


@pytest.mark.parametrize("topic", SPACE)
@pytest.mark.parametrize("mode", [FREE, AID])
@pytest.mark.parametrize("seed", range(32))
def test_spatial(topic, mode, seed):
    ex = spatial(topic, mode, seed)
    _, a, u, v, n = parameters(mode, seed)
    data = {name: path for name, path, _ in ex.traces}
    solution = " ".join(step for _, _, steps in ex.parts for step in steps)
    assert all(be > 0 and steps for _, be, steps in ex.parts)
    if topic == "Abstand Punkt–Gerade":
        p, f = data["Lot"]
        assert orthogonal(p - f, u) and (f - a).cross(u).norm() == 0
        assert str((p - a).cross(u).norm() / u.norm()) + " LE" in solution
    elif topic in ("Gerade und Gerade", "Abstand Gerade–Gerade"):
        g, h = (s.Line3D(*[s.Point3D(*p) for p in data[key]]) for key in ("g", "h"))
        common = g.intersection(h)
        kind = (
            "identisch"
            if common and isinstance(common[0], s.Line3D)
            else "schneidend"
            if common
            else "echt parallel"
            if g.is_parallel(h)
            else "windschief"
        )
        assert "Lage: " + kind in solution
        if "Kürzeste Verbindung" in data:
            p, q = data["Kürzeste Verbindung"]
            assert g.contains(s.Point3D(*p)) and h.contains(s.Point3D(*q))
            assert orthogonal(q - p, V(g.direction_ratio)) and orthogonal(
                q - p, V(h.direction_ratio)
            )
            assert str((q - p).norm()) + " LE" in solution
    elif topic == "Gerade und Ebene":
        p, q = data["g"]
        slope = n.dot(q - p)
        val = n.dot(p - a)
        if slope:
            f = data["Schnittpunkt"][0]
            assert n.dot(f - a) == 0 and (f - p).cross(q - p).norm() == 0
        else:
            assert ("Widerspruch" if val else "Identität") in solution
    elif topic == "Ebene und Ebene":
        e, h = [
            s.Plane(*[s.Point3D(*p) for p in data[key][:3]])
            for key in ("Ebene (E)", "Ebene (H)")
        ]
        if "Schnittgerade" in data:
            assert all(
                e.distance(s.Point3D(*p)) == h.distance(s.Point3D(*p)) == 0
                for p in data["Schnittgerade"]
            )
        else:
            assert e.is_parallel(h)
            assert ("dieselbe Ebene" in solution) == (h.distance(e.p1) == 0)
    elif topic == "Hesse-Normalenform":
        p, f = data["Lot"]
        if "Gerade" in data:
            l = s.Line3D(*[s.Point3D(*z) for z in data["Gerade"]])
            dist = l.distance(s.Point3D(*p))
        else:
            plane = s.Plane(*[s.Point3D(*z) for z in data["Ebene (E)"][:3]])
            dist = plane.distance(s.Point3D(*p))
        assert (
            s.simplify(dist - (p - f).norm()) == 0
            and str(s.simplify(dist)) + " LE" in solution
        )
    elif topic == "Ebenen darstellen":
        plane = s.Plane(*[s.Point3D(*data[key][0]) for key in ("A", "B", "C")])
        assert all(plane.distance(s.Point3D(*p)) == 0 for p in data["Ebene (ABC)"])
    elif topic == "Figuren, Körper und Modelle":
        a, b, c, _ = data["Grundfläche"]
        tip, f = data["Höhe"]
        vol = abs(s.det(s.Matrix.hstack(b - a, c - a, tip - a))) / 6
        assert (
            str(vol) + " m³" in solution
            and orthogonal(tip - f, b - a)
            and orthogonal(tip - f, c - a)
        )
    else:
        dirs = []
        for name, points in data.items():
            d = points[1] - points[0]
            if name.startswith("Ebene"):
                d = d.cross(points[2] - points[0])
            dirs.append(d)
        val = abs(dirs[0].dot(dirs[1])) / (dirs[0].norm() * dirs[1].norm())
        angle = (
            s.asin(val)
            if len([k for k in data if k.startswith("Ebene")]) == 1
            else s.acos(val)
        )
        assert f"{float(s.deg(angle)):.1f}°" in solution


@pytest.mark.parametrize("topic", CIRCLE)
@pytest.mark.parametrize("mode", [FREE, AID])
@pytest.mark.parametrize("seed", range(35))
def test_circles(topic, mode, seed):
    ex = circles(topic, mode, seed)
    paths = {k: p for k, p, _ in ex.traces}

    def get_circle(path):
        m = V(
            [
                (s.Rational(str(path[0][0])) + s.Rational(str(path[48][0]))) / 2,
                round(path[0][1]),
            ]
        )
        return m, s.Rational(str(path[0][0])) - m[0]

    m, r = get_circle(paths["Kreis K"])
    sols = " ".join(step for _, _, steps in ex.parts for step in steps)
    if topic == "Kreisgleichungen":
        assert paths["M"] == [m] and f"Radius {r} LE" in sols
    elif topic == "Punkt und Kreis":
        delta = (paths["P"][0] - m).norm() - r
        assert (
            "innen" if delta < 0 else "außen" if delta > 0 else "auf dem Kreis"
        ) in sols
    elif topic == "Kreistangenten":
        p = paths["P"][0]
        for key, path in paths.items():
            if not key.startswith("Berührpunkt"):
                continue
            t = path[0]
            first, last = paths[key.replace("Berührpunkt", "Tangente")]
            assert (t - m).norm() == r and orthogonal(t - m, last - first)
            assert s.det(s.Matrix.hstack(t - p, last - first)) == 0
    elif topic == "Kreis und Kreis":
        q, r2 = get_circle(paths["Kreis K₂"])
        d = (q - m).norm()
        points = [p[0] for k, p in paths.items() if k.startswith("S")]
        if d == 0 and r == r2:
            assert "Jeder Kreispunkt" in sols
        else:
            count = (
                0
                if d > r + r2 or d < abs(r - r2)
                else 1
                if d in (r + r2, abs(r - r2))
                else 2
            )
            assert len(points) == count
            for t in points:
                assert (t - m).norm() == r and (t - q).norm() == r2
    else:
        a, b = paths.get("Gerade", paths.get("Route"))
        ls = s.Line(s.Point(*a), s.Point(*b))
        truth = s.Circle(s.Point(*m), r).intersection(ls)
        drawn = [s.Point(*path[0]) for k, path in paths.items() if k.startswith("S")]
        assert set(drawn) == set(truth)
        if topic == "Anwendungen mit Kreisen":
            assert str(truth[0].distance(truth[1])) + " km" in sols


@pytest.mark.parametrize("seed", range(16))
@pytest.mark.parametrize("mode", [FREE, AID])
def test_exam(seed, mode):
    for fn in (exam, shore_exam):
        ex = fn(mode, seed)
        traces = {k: p for k, p, _ in ex.traces}
        steps = " ".join(t for _, _, ts in ex.parts for t in ts)
        assert sum(be for _, be, _ in ex.parts) == (5 if mode == FREE else 20)
        if fn == shore_exam:
            a, b = traces["Route"]
            m, f = traces["Lot"]
            p, q = traces["Eintritt"][0], traces["Austritt"][0]
            assert orthogonal(m - f, b - a) and (p - m).norm() == (q - m).norm()
            assert str((q - p).norm()) + " km" in steps
        elif mode == FREE:
            a, b, p = [traces[k][0] for k in ("A", "B", "P")]
            q, _, z, _ = traces["Dreiecke"]
            assert (
                orthogonal(b - a, p - a)
                and (p - a).norm() == (q - a).norm() == (z - a).norm()
            )
        else:
            a, b, c, _ = traces["Boden"]
            tip, f = traces["Höhe"]
            shape = traces["Schnittdreieck"]
            assert orthogonal(tip - f, b - a) and orthogonal(tip - f, c - a)
            assert shape[:3] == [(tip + i) / 2 for i in (a, b, c)]
            assert (
                str(abs(s.det(s.Matrix.hstack(b - a, c - a, tip - a))) / 6) + " m³"
                in steps
            )


@pytest.mark.parametrize("topic", [*SPACE, *CIRCLE, "Prüfungstraining", ACTIVE])
def test_retry_ui(topic, tmp_path, monkeypatch):
    monkeypatch.setenv("MATHEABI_LOCAL_TRACKER", "1")
    monkeypatch.setenv("MATHEABI_DATA", str(tmp_path))
    app = AppTest.from_file(str(Path(__file__).with_name("app.py"))).run()
    from curriculum import location
    topic={"Schnittwinkel":"Winkel Gerade–Ebene","Kreistangenten":"Tangenten durch äußeren Punkt"}.get(topic,topic)
    group=location(topic)[0] if topic!="Prüfungstraining" else topic
    app.sidebar.selectbox[0].select(group).run()
    if topic != "Prüfungstraining":
        app.sidebar.selectbox[1].select(location(topic)[1]).run()
        app.radio(key=f"topic:{group}:{location(topic)[1]}").set_value(topic).run()
    app.radio(key="mode").set_value(AID).run()

    def press(label):
        next(b for b in app.button if b.label == label).click().run()
        assert not app.exception

    press("Lösung anzeigen")
    press("Fehler speichern")
    assert len(entries()) == 1
    app.sidebar.selectbox[0].select("Fehler-Tracker").run()
    press("Aufgabe erneut lösen")
    assert app.radio(key="mode").value == AID and not any(
        h.value == "Lösungsweg" for h in app.subheader
    )
    row = entries()[0]
    seed = (
        app.session_state["seed_" + AID]
        if topic == ACTIVE
        else app.session_state["basics_sessions"][(topic, AID)][0]
    )
    assert seed == row["seed"]
    app.sidebar.selectbox[0].select("Fehler-Tracker").run()
    press("Als erledigt markieren")
    assert entries()[0]["done"]


def test_tracker_updates(tmp_path, monkeypatch):
    monkeypatch.setenv("MATHEABI_LOCAL_TRACKER", "1")
    monkeypatch.setenv("MATHEABI_DATA", str(tmp_path))
    save("Thema", FREE, 1, "Ansatz", "Erste Notiz")
    status("Thema", FREE, 1, True)
    save("Thema", FREE, 1, "Begründung", "Neue Notiz")
    assert (
        len(entries()) == 1
        and entries()[0]["note"] == "Neue Notiz"
        and not entries()[0]["done"]
    )


@pytest.mark.parametrize(
    "topic",
    ["Lineare Gleichungssysteme", "Vektoren und Verschiebungen", "Gerade und Ebene"],
)
@pytest.mark.parametrize("seed", range(16))
def test_additional(topic, seed):
    from extensions import additional

    ex = additional(topic, AID, seed)
    _, a, u, v, n = parameters(AID, seed)
    steps = " ".join(t for _, _, lines in ex.parts for t in lines)
    paths = {name: path for name, path, _ in ex.traces}
    if topic == "Gerade und Ebene":
        p, q = paths["Spiegelstrecke"]
        assert (q - p).cross(n).norm() == 0 and n.dot((p + q) / 2 - a) == 0
    elif topic == "Lineare Gleichungssysteme":
        xyz = s.symbols("x y z")
        eqs = [
            s.sympify(l) - int(r)
            for l, r in re.findall(r"\(\d\) (.*?) = (-?\d+)", ex.given)
        ]
        assert len(eqs) == 3
        result = s.linsolve(eqs, xyz)
        assert (result == s.EmptySet) == ("leer" in steps)
        if result != s.EmptySet:
            free = set().union(*(x.free_symbols for x in next(iter(result))))
            assert len(free) == 1
    else:
        assert paths["Ortsvektor"][1] + paths["Gegenvektor"][1] == 0 * a


def test_ai_optional(monkeypatch):
    import explanations, io

    monkeypatch.delenv("MATHEABI_AI_URL", raising=False)
    assert not explanations.available()
    monkeypatch.setenv("MATHEABI_AI_URL", "http://localhost/example")
    monkeypatch.setenv("MATHEABI_AI_MODEL", "test")
    assert explanations.available()

    def reply(content):
        import json

        return io.BytesIO(
            json.dumps({"choices": [{"message": {"content": content}}]}).encode()
        )

    monkeypatch.setattr(
        explanations,
        "urlopen",
        lambda *a, **kw: reply("Das Lot steht senkrecht auf der Ebene."),
    )
    assert "senkrecht" in explanations.explanation("Lot", "Normalenrichtung")
    monkeypatch.setattr(
        explanations, "urlopen", lambda *a, **kw: reply("Der Abstand beträgt 13.")
    )
    with pytest.raises(ValueError):
        explanations.explanation("Lot", "Normalenrichtung")
