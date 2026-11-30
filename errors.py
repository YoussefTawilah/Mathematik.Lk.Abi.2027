import sqlite3
import streamlit as st
from contextlib import closing
from pathlib import Path
import os

CATEGORIES = [
    "Ansatz",
    "Vorzeichen oder Rechnung",
    "Geometrische Deutung",
    "Begründung",
    "Auftrag überlesen",
]


def run(sql, args=(), read=False):
    folder = Path(os.getenv("MATHEABI_DATA") or Path.home() / ".matheabi")
    folder.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(folder / "lernen.sqlite3", timeout=5)) as db, db:
        db.row_factory = sqlite3.Row
        db.execute("""CREATE TABLE IF NOT EXISTS errors(
            topic TEXT NOT NULL, mode TEXT NOT NULL, seed INTEGER NOT NULL,
            category TEXT NOT NULL, note TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0,
            updated TEXT NOT NULL, PRIMARY KEY(topic,mode,seed))""")
        cur = db.execute(sql, args)
        if read:
            return [dict(row) for row in cur.fetchall()]


def local_tracker():
    return os.getenv("MATHEABI_LOCAL_TRACKER") == "1"


def session_rows():
    return st.session_state.setdefault("private_error_rows", {})


def save(topic, mode, seed, category, note):
    if not local_tracker():
        rows = session_rows()
        key = (topic, mode, seed)
        rows.pop(key, None)
        rows[key] = dict(topic=topic, mode=mode, seed=seed, category=category, note=note, done=False)
        return
    run(
        """INSERT INTO errors VALUES(?,?,?,?,?,0,datetime('now'))
        ON CONFLICT(topic,mode,seed) DO UPDATE SET category=excluded.category,
        note=excluded.note,done=0,updated=excluded.updated""",
        (topic, mode, seed, category, note),
    )


def entries():
    if not local_tracker():
        return sorted(reversed(session_rows().values()), key=lambda row: row["done"])
    return run(
        "SELECT * FROM errors ORDER BY done, updated DESC, rowid DESC", read=True
    )


def status(topic, mode, seed, done):
    if not local_tracker():
        row = session_rows().get((topic, mode, seed))
        if row is not None:
            row["done"] = done
        return
    run(
        "UPDATE errors SET done=?,updated=datetime('now') WHERE topic=? AND mode=? AND seed=?",
        (int(done), topic, mode, seed),
    )
