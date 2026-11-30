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
    app.sidebar.selectbox[0].select("Kreise in der Ebene").run()
    assert not app.exception
    assert app.title[0].value == "Kreisgleichung aufstellen"


def test_distance_topics_are_directly_selectable():
    app = AppTest.from_file(str(Path(__file__).with_name("app.py"))).run()
    key = "topic:Geraden und Ebenen:Abstände berechnen"
    topics = ["Abstand Punkt–Ebene", "Abstand Punkt–Gerade", "Abstand Gerade–Gerade"]
    assert app.main.radio(key=key).options == topics
    for topic in topics:
        app.main.radio(key=key).set_value(topic).run()
        assert app.title[0].value == topic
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
