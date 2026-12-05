import re
import sqlite3
import streamlit as st
from basics import chart, exercise, TOPICS
from catalog import ACTIVE
from circles import circles, circle_plot, IDEAS as CIRCLE
from extensions import additional
from space import spatial, IDEAS as SPACE
from figure import transfer_diagram, display_plane
from lernplots import Lot
from errors import CATEGORIES, entries, save, status, local_tracker
from geometry import FREE, AID
from view3d import show
from curriculum import BASE
from practice import make, HINTS
from transfer import NEW, new_seed, generate_exam, family
import explanations

EXAM = "Prüfungstraining"
IDEAS = {
    **TOPICS,
    **SPACE,
    **CIRCLE,
    EXAM: "Notiere zuerst die gesuchten Größen und die gegebenen Objekte. Markiere, welche Ergebnisse du in späteren Teilaufgaben wiederverwenden kannst.",
    ACTIVE: "Der kürzeste Weg zur Ebene führt senkrecht auf sie. Die Normale liefert seine Richtung.",
}


def math_text(text):
    """Schulübliche Zeichen statt der Klartextnotation des CAS."""
    text = text.replace("**2", "²").replace("**3", "³").replace("sqrt(", "√(")
    text = (
        text.replace("*", "·").replace("acos(", "arccos(").replace("asin(", "arcsin(")
    )
    return re.sub(r"(?<=\d)\.(?=\d)", ",", text)


def note_form(topic, mode, seed, reference=None):
    with st.expander("Fehler für die Wiederholung merken"):
        if not local_tracker():
            st.caption("Nur für diese Sitzung. Beim Neuladen beginnt eine neue Liste.")
        with st.form(f"note:{topic}:{mode}:{seed}"):
            category = st.selectbox("Woran lag es?", CATEGORIES)
            note = st.text_input("Deine Notiz (optional)", max_chars=500)
            if st.form_submit_button("Fehler speichern"):
                try:
                    save(topic, mode, seed, category, note)
                    st.success("Im Fehler-Tracker gespeichert.")
                except (OSError, sqlite3.Error):
                    st.error(
                        "Der Lernstand konnte nicht gespeichert werden. Prüfe die Schreibrechte im persönlichen Ordner."
                    )
    if explanations.available():
        key = f"ai:{topic}:{mode}:{seed}"
        if st.button("Grundidee anders erklären lassen"):
            try:
                st.session_state[key] = explanations.explanation(
                    topic, reference or HINTS.get(topic, IDEAS[BASE.get(topic, topic)])
                )
            except Exception:
                st.warning(
                    "Der Zusatzhinweis ist gerade nicht verfügbar. Der berechnete Lösungsweg steht oben."
                )
        if key in st.session_state:
            st.caption("Optionaler KI-Hinweis")
            st.text(st.session_state[key])


def journal_from_tracker(item):
    st.session_state["journal_edit"] = dict(topic=item["topic"], category=item["category"],
        source=f"App · {item['mode']} · Variante {item['seed']}", attempt=item["note"])
    st.session_state["page"] = "Fehlerbuch"


def tracker():
    st.title("Fehler-Tracker")
    if not local_tracker():
        st.caption("Deine Fehlerliste gilt für diese Sitzung. Beim Neuladen der Seite beginnt eine neue Liste.")
    try:
        rows = entries()
    except (OSError, sqlite3.Error):
        st.error("Der Lernstand lässt sich gerade nicht lesen.")
        return
    if not rows:
        st.info(
            "Deine Liste ist leer. Öffne nach einer Aufgabe den Lösungsweg und wähle „Fehler für die Wiederholung merken“."
        )
        return
    show = st.toggle("Auch erledigte Aufgaben anzeigen")
    st.caption(
        f"{sum(not r['done'] for r in rows)} offen · {sum(r['done'] for r in rows)} erledigt"
    )
    for item in rows:
        topic, mode, seed = (item[k] for k in ("topic", "mode", "seed"))
        if item["done"] and not show:
            continue
        with st.container(border=True):
            st.markdown(f"**{topic}** · {mode}")
            st.write(item["category"] + (" · erledigt" if item["done"] else " · offen"))
            if item["note"]:
                st.text(item["note"])
            st.button("Ins Fehlerbuch übernehmen", key=f"journal:{topic}:{mode}:{seed}",
                      on_click=journal_from_tracker, args=(item,))
            if st.button("Aufgabe erneut lösen", key=f"retry:{topic}:{mode}:{seed}"):
                st.session_state["retry"] = (topic, mode, seed)
                st.rerun()
            if st.button(
                "Erneut öffnen" if item["done"] else "Als erledigt markieren",
                key=f"done:{topic}:{mode}:{seed}",
            ):
                try:
                    status(topic, mode, seed, not item["done"])
                    st.rerun()
                except (OSError, sqlite3.Error):
                    st.error("Änderung konnte nicht gespeichert werden.")


def lesson(topic):
    if topic != EXAM:
        with st.expander("Grundidee verstehen"):
            st.write(HINTS.get(topic, IDEAS[BASE.get(topic, topic)]))
    mode = st.radio("Übungsbereich", [FREE, AID], horizontal=True, key="mode")
    tasks = st.session_state.setdefault("basics_sessions", {})
    unit = (topic, mode)

    def build(seed):
        if topic == EXAM:
            return generate_exam(mode, seed)
        if (
            seed < NEW
            and topic
            in (
                "Lineare Gleichungssysteme",
                "Vektoren und Verschiebungen",
                "Gerade und Ebene",
            )
            and seed % 4 == 1
        ):
            return additional(topic, mode, seed)
        return make(topic, mode, seed)

    fresh = st.button("Neue Aufgabe")
    if unit not in tasks:
        tasks[unit] = (new_seed(), False)
    elif fresh:
        old_seed = tasks[unit][0]
        old = build(old_seed)
        seed = new_seed(old_seed)
        while build(seed).given == old.given and build(seed).parts == old.parts:
            seed = new_seed(old_seed)
        tasks[unit] = (seed, False)
    seed, reveal = tasks[unit]
    ex = build(seed)
    if topic == EXAM:
        origins = [
            "Raumgeometrie und Modellierung",
            "Kreisgeometrie und Anwendung",
            "Nachweis am Körper" if mode == FREE else "Schnittfigur und Flächenminimum",
            "Abstand rückwärts bestimmen"
            if mode == FREE
            else "Dachfläche, Bahn und Gültigkeit des Modells",
        ]
        st.caption("Eigene Prüfungsvariante · " + origins[family(seed)])
        if mode == FREE:
            examples = [
                "Wie in Körperaufgaben aus Teil 1 werden mehrere Forderungen an einen Punkt verknüpft. Die Variante verbindet Orthogonalität, Lage und Streckenlänge.",
                "Diese Variante übt den Lehrplanpunkt Kreis und Gerade. Die Punktzahl orientiert sich am Format einer kurzen Übung.",
                "Die Variante verbindet einen geometrischen Nachweis mit einer Ebenengleichung. Eine Ebene aus Körperpunkten wird beispielsweise 2023 in Teil 2, Aufgabe 2a verlangt.",
                "2026, Teil 1: Senkrechtstellung nachweisen und einen Punkt mit vorgegebenem Ebenenabstand finden. Hier suchst du beide Punkte und begründest die beiden Vorzeichen.",
            ]
        else:
            examples = [
                "2023, Teil 2, Aufgabe 2a/b und 2025, Teil 2, Aufgabe 2b/c verbinden Körpergeometrie mit Ebenengleichungen, Normalen und Winkeln. Diese Variante ergänzt Höhe, Volumen und eine parallele Schnittebene.",
                "Lehrplanbasierte Modellaufgabe zu Kreisen. Reichweite, Fahrzeit und Tangente sind eigene Teilfragen.",
                "2025, Teil 2, Aufgabe 2d/e: Ein parameterabhängiger Schnitt durch eine Pyramide führt zu einem kleinsten Flächeninhalt. Hier leitest du den Flächenterm für einen anderen Körper selbst her.",
                "2026, Teil 2, Aufgabe 2: Rechenergebnisse an einer ebenen Sportanlage geometrisch deuten. Hier entscheidest du zusätzlich, ob ein rechnerischer Durchstoßpunkt das begrenzte Dach trifft.",
            ]
        with st.expander("Bezug zu Lehrplan und Prüfungen"):
            st.write(examples[family(seed)])
            st.caption(
                "Eigene Aufgabe und BE-Verteilung. Bearbeitungszeit und Schwierigkeit können von der Originalprüfung abweichen."
            )

    def uncover():
        tasks[unit] = (seed, True)

    render_exercise(ex, topic, mode, seed, reveal, uncover)


def render_exercise(ex, topic, mode, seed, reveal, uncover):
    if topic in (ACTIVE,"Abstand Punkt–Gerade"):
        left, right = st.container(), st.container()
    else:
        left, right = st.columns([1, 1])
    with left:
        st.subheader(f"Aufgabe · {sum(p[1] for p in ex.parts)} BE")
        st.write(math_text(ex.given))
        for letter, (prompt, be, _) in zip("abcdef", ex.parts):
            st.markdown(f"**{letter}) {be} BE** · {prompt}")
        if st.button("Lösung anzeigen", type="primary"):
            uncover()
            reveal = True
    with right:
        planar = BASE.get(topic, topic) in CIRCLE or (
            topic == EXAM and family(seed) == 1
        )
        flat = planar and st.toggle("Draufsicht (2D)", key="planar_view")
        fig = circle_plot(ex, reveal, flat=flat) if planar else chart(ex, reveal)
        if topic == "Abstand Punkt–Gerade":
            paths = {name: points for name,points,_ in ex.traces}
            start,end = paths["g"]
            Lot(paths["P"][0],(start+end)/2,(end-start)/8).display(f"{topic}:{mode}:{seed}",reveal)
            if reveal and "Spiegelpunkt" in paths:
                with st.expander("Spiegelpunkt im Raum"):
                    show(fig, f"Spiegelung:{mode}:{seed}")
        elif topic == ACTIVE:
            display_plane(transfer_diagram(ex,reveal), f"{topic}:{mode}:{seed}")
        else:
            show(fig, f"{topic}:{mode}:{seed}", flat=bool(flat))
    if reveal:
        st.subheader("Lösungsweg")
        for letter, (_, be, steps) in zip("abcdef", ex.parts):
            st.markdown(f"**Teil {letter} · {be} BE**")
            lines = [line for step in steps for line in re.split(r"(?<=\.)\s+(?=[A-ZÄÖÜ])|(?<=BE\))\.\s+", step)]
            for index, line in enumerate(lines, 1):
                st.caption(f"Schritt {index}")
                st.write(math_text(line))
        st.caption(
            "Eigener Bewertungsvorschlag · Gleichwertige Lösungswege sind möglich."
        )
        note_form(topic, mode, seed)
