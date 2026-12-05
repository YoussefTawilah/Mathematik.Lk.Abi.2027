"""Persönliches Fehlerbuch für App-Aufgaben, Unterricht und Probeklausuren."""
import json
import sqlite3
from datetime import date, datetime, timedelta
from uuid import UUID, uuid4
from zoneinfo import ZoneInfo

import streamlit as st

from errors import CATEGORIES, local_tracker, run

GROUPS = ["Analysis", "Analytische Geometrie", "Stochastik", "Gebietsübergreifend"]
STATES = ["Offen", "Noch unsicher", "Sicher gelöst"]
FIELDS = ["topic", "source", "part", "attempt", "cause", "correction", "rule", "review"]


def today():
    return datetime.now(ZoneInfo("Europe/Berlin")).date()


def book():
    if not local_tracker():
        return dict(st.session_state.setdefault("journal", {}))
    run("CREATE TABLE IF NOT EXISTS journal (id TEXT PRIMARY KEY, entry TEXT NOT NULL)")
    return {row["id"]: json.loads(row["entry"]) for row in run("SELECT * FROM journal", read=True)}


def store(items):
    if local_tracker():
        # Alle geprüften Einträge einer Sicherung in einer Transaktion übernehmen.
        run("""INSERT OR REPLACE INTO journal(id,entry)
               SELECT json_extract(value,'$.id'), value FROM json_each(?)""",
            (json.dumps(items, ensure_ascii=False),))
    else:
        st.session_state.setdefault("journal", {}).update({item["id"]:item for item in items})


def backup(items):
    return json.dumps({"version":1,"entries":list(items)}, ensure_ascii=False, indent=2)


def restore(data):
    if len(data)>4_000_000:
        raise ValueError
    doc = json.loads(data)
    if not isinstance(doc,dict) or doc.get("version")!=1 or not isinstance(doc.get("entries"),list):
        raise ValueError
    items = doc["entries"]
    seen = set()
    for item in items:
        if not isinstance(item,dict) or any(not isinstance(item.get(k),str) for k in
                [*FIELDS,"id","group","category","state","day","due"]):
            raise ValueError
        if str(UUID(item["id"]))!=item["id"] or item["id"] in seen:
            raise ValueError
        seen.add(item["id"])
        for key in ("day","due"):
            date.fromisoformat(item[key])
        if (item["group"] not in GROUPS or item["category"] not in CATEGORIES
                or item["state"] not in STATES or not item["topic"].strip()
                or not any(item[k].strip() for k in ("attempt","cause","correction"))
                or any(len(item[k])>4000 for k in FIELDS)):
            raise ValueError
    return items


def editor(item, key):
    with st.form(key):
        group = st.selectbox("Fachgebiet", GROUPS, index=GROUPS.index(item.get("group",GROUPS[0])))
        topic = st.text_input("Thema oder Aufgabentitel", item.get("topic",""), max_chars=500)
        source = st.text_input("Quelle (z. B. Probeklausur 2024)", item.get("source",""), max_chars=500)
        part = st.text_input("Teilaufgabe (z. B. 2c)", item.get("part",""),max_chars=100)
        category = st.selectbox("Fehlerart", CATEGORIES,index=CATEGORIES.index(item.get("category",CATEGORIES[0])))
        attempt = st.text_area("Mein Rechenweg bis zum ersten falschen Schritt",item.get("attempt",""),max_chars=4000)
        cause = st.text_area("Warum ist mir der Fehler passiert?",item.get("cause",""),max_chars=4000)
        correction = st.text_area("So lautet die richtige Rechnung",item.get("correction",""),max_chars=4000)
        rule = st.text_area("Woran erkenne oder prüfe ich das beim nächsten Mal?",item.get("rule",""),max_chars=4000)
        due = st.date_input("Wiederholen am",date.fromisoformat(item["due"]) if "due" in item else today()+timedelta(days=3))
        state = st.selectbox("Lernstand",STATES,index=STATES.index(item.get("state",STATES[0])))
        review = st.text_area("Ergebnis der Wiederholung",item.get("review",""),max_chars=4000)
        if st.form_submit_button("Eintrag speichern"):
            if not topic.strip() or not any(x.strip() for x in (attempt,cause,correction)) or not due:
                st.warning("Ergänze das Thema, einen Wiederholungstermin und mindestens eine Notiz zu Rechnung, Ursache oder Korrektur.")
                return
            record = dict(id=item.get("id") or str(uuid4()), day=item.get("day",today().isoformat()),
                          group=group, topic=topic.strip(), source=source, part=part, category=category,
                          attempt=attempt, cause=cause, correction=correction, rule=rule, due=due.isoformat(),
                          state=state, review=review)
            store([record])
            st.session_state.pop("journal_edit",None)
            st.session_state["journal_notice"]="Eintrag gespeichert."
            st.rerun()


def show():
    st.title("Fehlerbuch")
    if not local_tracker():
        st.caption("Deine Einträge bleiben in dieser Sitzung. Lade vor dem Schließen oder Neuladen eine Sicherung herunter. Du kannst sie später auch auf dem Handy einlesen.")
    try:
        display()
    except (OSError, sqlite3.Error):
        st.error("Das Fehlerbuch konnte nicht gelesen oder gespeichert werden. Prüfe die Schreibrechte im persönlichen Datenordner.")


def display():
    items = book()
    if "journal_notice" in st.session_state:
        st.success(st.session_state.pop("journal_notice"))
    if "journal_edit" in st.session_state:
        draft = st.session_state["journal_edit"]
        if st.button("Zur Übersicht"):
            del st.session_state["journal_edit"]
            st.rerun()
        editor(draft,"journal_form:"+draft.get("id","neu"))
        return
    if st.button("Neuer Eintrag",type="primary"):
        st.session_state["journal_edit"]={}
        st.rerun()
    with st.expander("Sicherung herunterladen oder einlesen"):
        st.download_button("Fehlerbuch herunterladen", backup(items.values()),"Mathe-Fehlerbuch.json","application/json")
        file = st.file_uploader("Gesichertes Fehlerbuch auswählen",type=["json"])
        if st.button("Fehlende Einträge übernehmen",disabled=file is None):
            try:
                new = [r for r in restore(file.getvalue()) if r["id"] not in items]
            except (ValueError,TypeError,UnicodeError,RecursionError):
                st.error("Diese Datei ist keine gültige Fehlerbuch-Sicherung.")
            else:
                store(new)
                st.session_state["journal_notice"]=f"{len(new)} Einträge hinzugefügt. Vorhandene Einträge bleiben erhalten."
                st.rerun()
    if not items:
        st.info("Lege einen eigenen Eintrag an oder öffne eine gemerkte Aufgabe im Fehler-Tracker und wähle „Ins Fehlerbuch übernehmen“.")
        return
    group = st.selectbox("Nach Fachgebiet filtern",["Alle",*GROUPS])
    due_only = st.checkbox("Nur fällige Wiederholungen")
    for item in sorted(items.values(),key=lambda r:(r["state"]==STATES[-1],r["due"],r["topic"])):
        if group not in ("Alle",item["group"]):
            continue
        if due_only and (item["state"]==STATES[-1] or item["due"]>today().isoformat()):
            continue
        with st.expander(f"{item['topic']} {item['part']} · {item['state']}"):
            st.write(f"{item['group']} · {item['category']} · Erfasst am {item['day']} · Wiederholen am {item['due']}")
            for field,label in [("source","Quelle"),("attempt","Mein Rechenweg"),("cause","Ursache"),
                                ("correction","Richtige Rechnung"),("rule","Mein Merksatz"),("review","Ergebnis der Wiederholung")]:
                if item[field]:
                    st.markdown(f"**{label}**")
                    st.text(item[field])
            if st.button("Eintrag bearbeiten",key="edit:"+item["id"]):
                st.session_state["journal_edit"]=item
                st.rerun()
