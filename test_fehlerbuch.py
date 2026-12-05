import json
from uuid import uuid4

import pytest
from streamlit.testing.v1 import AppTest

from fehlerbuch import FIELDS, GROUPS, STATES, backup, book, restore, store
from errors import CATEGORIES


def test_local_restore_and_edit(tmp_path, monkeypatch):
    monkeypatch.setenv("MATHEABI_DATA",str(tmp_path))
    monkeypatch.setenv("MATHEABI_LOCAL_TRACKER","1")
    item = dict.fromkeys(FIELDS,"")
    item.update(id=str(uuid4()),topic="Abstände",cause="Richtung verwechselt",day="2026-12-05",due="2026-12-08",
                state=STATES[0],group=GROUPS[1],category=CATEGORIES[0])
    assert book()=={}
    store(restore(backup([item])))
    assert book()[item["id"]]==item
    store([dict(item,review="Ohne Hilfe gelöst",state=STATES[-1])])
    assert len(book())==1 and book()[item["id"]]["review"]=="Ohne Hilfe gelöst"
    with pytest.raises(ValueError):
        restore(backup([item,item]))
    with pytest.raises(ValueError):
        restore(json.dumps({"version":1,"entries":[{}]}))


def test_journal_session(monkeypatch):
    monkeypatch.delenv("MATHEABI_LOCAL_TRACKER",raising=False)
    app = AppTest.from_file("app.py",default_timeout=15).run()
    app.radio(key="page").set_value("Fehlerbuch").run()
    def click(label):
        next(b for b in app.button if b.label==label).click().run()
        assert not app.exception
    click("Neuer Eintrag")
    app.text_input[0].input("Lot auf eine Ebene")
    app.text_area[0].input("Richtungsvektor statt Normalenvektor eingesetzt.")
    click("Eintrag speichern")
    click("Eintrag bearbeiten")
    app.text_area[2].input("Lotrichtung ist der Normalenvektor.")
    click("Eintrag speichern")
    saved=list(app.session_state["journal"].values())
    assert len(saved)==1 and saved[0]["correction"].startswith("Lotrichtung")
