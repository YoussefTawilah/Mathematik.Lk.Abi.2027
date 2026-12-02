from pathlib import Path
from streamlit.testing.v1 import AppTest
from geometry import AID, FREE


def test_learning_session():
    app = AppTest.from_file(str(Path(__file__).with_name("app.py"))).run()
    def revealed():
        assert not app.exception
        return any(h.value == "Lösungsweg" for h in app.subheader)

    def press(label):
        next(b for b in app.button if b.label == label).click().run()

    app.selectbox(key="group").select("2").run()
    app.selectbox(key="unit:2").select("2.3").run()
    app.radio(key="leaf:2.3").set_value("2.3.2").run()
    assert not revealed()
    press("Lösung anzeigen")
    assert revealed()
    app.radio(key="mode").set_value(AID).run()
    assert not revealed()
    press("Lösung anzeigen")
    assert revealed()
    app.radio(key="mode").set_value(FREE).run()
    assert revealed()
    seed = app.session_state["seed_" + FREE]
    press("Neue Aufgabe")
    assert not revealed() and app.session_state["seed_" + FREE] != seed
    app.selectbox(key="unit:2").select("2.4").run()
    assert not app.exception
    assert app.title[0].value .startswith("2.4.1 ")


def test_distance_topics_are_directly_selectable():
    app = AppTest.from_file(str(Path(__file__).with_name("app.py"))).run()
    from syllabus import LABELS
    app.selectbox(key="group").select("2").run()
    app.selectbox(key="unit:2").select("2.3").run()
    for topic in ["2.3.2","2.3.3","2.3.4"]:
        app.radio(key="leaf:2.3").set_value(topic).run()
        assert app.title[0].value == LABELS[topic]
        assert not app.exception
        assert all(h.value != "Lösungsweg" for h in app.subheader)


def test_cloud_tracker_isolated(tmp_path, monkeypatch):
    from errors import entries, save, status
    import errors
    monkeypatch.delenv("MATHEABI_LOCAL_TRACKER", raising=False)
    monkeypatch.setenv("MATHEABI_DATA", str(tmp_path))
    first, second = {}, {}
    monkeypatch.setattr(errors.st, "session_state", first)
    save("Punkt–Ebene", FREE, 123, "Ansatz", "Meine Notiz")
    monkeypatch.setattr(errors.st, "session_state", second)
    assert entries() == []
    save("Punkt–Ebene", FREE, 123, "Ansatz", "Andere Notiz")
    status("Punkt–Ebene", FREE, 123, True)
    monkeypatch.setattr(errors.st, "session_state", first)
    assert entries()[0]["note"] == "Meine Notiz" and not entries()[0]["done"]
    assert list(tmp_path.iterdir()) == []
