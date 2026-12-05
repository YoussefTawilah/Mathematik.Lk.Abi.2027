from transfer import new_seed, NEW, distance_exam, equal_distance

import streamlit as st
import sympy as sp

from learning_ui import EXAM, lesson, note_form, tracker, render_exercise
from oberstufe import PLAN as COURSE_PLAN
from course_ui import course_lesson
from aufgabenarten import MIX
from lesson_screen import mixed_lesson
from vertiefung import FACH, TRANSFERAUSWAHL, UEBUNGEN, build as build_extra
from aufgabenserien import TITEL as SERIEN, build as build_series
from fehlerbuch import show as show_journal
from wochenplan import show as show_plan
from catalog import ACTIVE
from curriculum import PLAN, BASE
from figure import diagram, display_plane
from geometry import AID, FREE, generate


def coords(v):
    return r"\left(" + r"\mid ".join(sp.latex(a) for a in v) + r"\right)"


st.set_page_config(page_title="Mathe-LK · Abitur 2027", layout="wide")
st.sidebar.title("Mathe-LK · Abitur 2027")
TRACKER = "Fehler-Tracker"
from syllabus import OUTLINE, LABELS, TARGET, BUNDLES
from teilgebiete import build as build_special
from oberstufe import analysis, statistics

TOOLS = "Weitere Übungen"
legacy = {topic: group for group, units in COURSE_PLAN.items()
          for leaves in units.values() for topic in leaves}
geometry_topics = list(dict.fromkeys(t for units in PLAN.values() for leaves in units.values() for t in leaves))
extras = list(dict.fromkeys([EXAM, *geometry_topics, *BASE.values(), *legacy]))
if "retry" in st.session_state:
    saved, mode, seed = st.session_state.pop("retry")
    number = next((n for n in TARGET if LABELS[n] == saved), None)
    variant = next((key for key, (title, _, _) in BUNDLES.items() if saved == f"{title} · {MIX}"), None)
    if saved in SERIEN.values():
        group = next(key for key, title in SERIEN.items() if title == saved)
        st.session_state.update(page="Mehrteilige Aufgaben", serie_group=group)
    elif any(saved in topics for topics in TRANSFERAUSWAHL.values()):
        group = next(k for k,topics in TRANSFERAUSWAHL.items() if saved in topics)
        st.session_state.update(page="Transferaufgaben", transfer_group=group, **{f"transferfall:{group}":saved})
    elif saved in UEBUNGEN.values():
        unit = next(k for k,v in UEBUNGEN.items() if v == saved)
        group = unit.split(".")[0]
        st.session_state.update(page="Inhaltsverzeichnis", group=group,
                                **{f"bundle:{group}":unit, f"training:{unit}":"Vertiefung"})
    elif variant:
        group = variant.split(".")[0]
        st.session_state.update(page="Inhaltsverzeichnis", group=group,
                                **{f"bundle:{group}":variant, f"training:{variant}":MIX})
    elif number:
        unit = next(k for k, (_, goals, _) in BUNDLES.items() if number in goals)
        group = unit.split(".")[0]
        st.session_state.update(page="Inhaltsverzeichnis", group=group,
                                **{f"bundle:{group}":unit, f"goal:{unit}":number, f"training:{unit}":"Einzelnes Lernziel"})
    else:
        st.session_state.update(page=TOOLS, extra=saved)
    st.session_state["mode"] = mode
    st.session_state.setdefault("basics_sessions", {})[(saved, mode)] = (seed, False)
    if saved == ACTIVE:
        st.session_state[f"seed_{mode}"] = seed
        st.session_state[f"reveal_{mode}"] = False

page = st.sidebar.radio("Navigation", ["Inhaltsverzeichnis","Transferaufgaben","Mehrteilige Aufgaben","Lernplan",TOOLS,TRACKER,"Fehlerbuch"],key="page")
if page == "Mehrteilige Aufgaben":
    group = st.sidebar.selectbox("Fachgebiet", list(FACH), format_func=FACH.get, key="serie_group")
    course_lesson(FACH[group], SERIEN[group], build_series)
    st.stop()
if page == "Lernplan":
    show_plan()
    st.stop()
if page == "Transferaufgaben":
    st.title("Transferaufgaben")
    with st.expander("Vergleich mit einer Originalprüfung"):
        st.markdown("Die Übungen sind eigene, kürzere Aufgabenserien mit wechselnden Zahlen. "
                    "Den vollständigen zweiten Prüfungsteil findest du hier: "
                    "[Mathe-Abitur Sachsen-Anhalt 2024 · erhöhtes Niveau · Teil 2 (PDF)]"
                    "(https://www.bildung-lsa.de/files/7b813937649657c8710d2f97f06bb735/2024_Ma_eAN_Aufgaben_Teil2_V_.pdf)")
    group = st.sidebar.selectbox("Fachgebiet", list(FACH), format_func=FACH.get, key="transfer_group")
    topic = st.sidebar.selectbox("Aufgabe", TRANSFERAUSWAHL[group], key=f"transferfall:{group}")
    st.subheader(topic)
    course_lesson(FACH[group], topic, build_extra, show_title=False)
    st.stop()
if page == "Fehlerbuch":
    show_journal()
    st.stop()
if page == TRACKER:
    tracker()
    st.stop()
if page == TOOLS:
    topic = st.sidebar.selectbox("Übung", extras, key="extra")
    title = topic
    if topic in legacy:
        course_lesson(legacy[topic], topic, analysis if legacy[topic]=="Analysis" else statistics)
        st.stop()
else:
    group = st.sidebar.selectbox("Fachgebiet", list(OUTLINE), format_func=LABELS.get,key="group")
    units = [key for key in BUNDLES if key.startswith(group + ".")]
    unit = st.sidebar.selectbox("Thema", units, format_func=lambda k: BUNDLES[k][0], key=f"bundle:{group}")
    heading, goals, explanation = BUNDLES[unit]
    st.title(heading)
    with st.expander("Erklärung und Rechenbeispiel"):
        st.markdown(explanation)
    options = [MIX, "Einzelnes Lernziel"]
    if unit in UEBUNGEN:
        options.append("Vertiefung")
    training = st.radio("Training", options, horizontal=True, key=f"training:{unit}")
    if training == "Vertiefung":
        st.subheader(UEBUNGEN[unit])
        course_lesson(FACH[group], UEBUNGEN[unit], build_extra, show_title=False)
        st.stop()
    if training == MIX:
        mixed_lesson(LABELS[group].split(" ", 1)[1], unit, heading)
        st.stop()
    number = goals[0]
    if len(goals) > 1:
        number = st.selectbox("Lernziel zum Üben", goals,
                              format_func=lambda k: LABELS[k].split(" ", 1)[1], key=f"goal:{unit}")
    topic, title = TARGET[number], LABELS[number]
    if number=="2.1.7":
        topic = "Gerade zeichnen" if unit=="2.2" else "Ebene zeichnen"
    if topic == number or topic in legacy:
        generator = build_special if topic==number else analysis if group=="1" else statistics
        course_lesson(LABELS[group].split(" ",1)[1], title,
                      lambda _, mode, seed: generator(topic,mode,seed), show_title=False)
        st.stop()
if page == TOOLS:
    st.title(title)
if topic != ACTIVE:
    lesson(topic)
    st.stop()

with st.expander("Grundidee verstehen"):
    st.write(
        "Stell dir vor, P schwebt über einem schrägen Brett. Der kürzeste Weg zum Brett führt senkrecht auf seine Fläche. Sein Endpunkt heißt Lotfuß F. Zu jedem anderen Punkt Q der Ebene entsteht ein rechtwinkliges Dreieck PFQ. Die Hypotenuse PQ ist länger als PF."
    )
    st.latex(r"E:\ \vec n\cdot\vec x=k,\qquad g:\ \vec x=\vec p+t\vec n")
    st.write(
        "Die Koeffizienten der Ebene liefern die Lotrichtung. Setzt du die Lotgerade in E ein, findest du den Parameter für F. Die Länge von PF ist der Abstand."
    )
mode = st.radio("Übungsbereich", [FREE, AID], horizontal=True, key="mode")
seed_key, reveal_key = f"seed_{mode}", f"reveal_{mode}"
if seed_key not in st.session_state:
    st.session_state[seed_key] = new_seed()
if st.button("Neue Aufgabe"):
    previous = generate(mode, st.session_state[seed_key])
    seed = new_seed(st.session_state[seed_key])
    while generate(mode, seed) == previous:
        seed = new_seed(st.session_state[seed_key])
    st.session_state[seed_key] = seed
    st.session_state[reveal_key] = False
seed = st.session_state[seed_key]
if seed >= NEW and seed % 2:
    ex = distance_exam(mode, seed) if seed % 4 == 1 else equal_distance(mode, seed)

    def uncover():
        st.session_state[reveal_key] = True

    render_exercise(
        ex, ACTIVE, mode, seed, st.session_state.get(reveal_key, False), uncover
    )
    st.stop()
task = generate(mode, st.session_state[seed_key])
n, p = task.n, task.p
xyz = sp.Matrix(sp.symbols("x y z"))
left, right = st.container(), st.container()
with left:
    st.subheader("Lot auf eine Ebene" if mode == FREE else "Messpunkt im Tunnelmodell")
    if mode == AID:
        st.write(
            "Eine ebene Tunnelwand wird im Modell durch die unbegrenzte Ebene E beschrieben. P ist ein Messpunkt. Eine Längeneinheit entspricht einem Meter."
        )
    st.latex(rf"E:\ {sp.latex(n.dot(xyz))}={task.k},\quad P{coords(p)}")
    if mode == FREE:
        st.markdown(
            "**a) 2 BE** · Geben Sie eine Lotgerade durch P an und begründen Sie ihre Richtung."
        )
        st.markdown(
            "**b) 2 BE** · Berechnen Sie den Lotfußpunkt F."
        )
        st.markdown("**c) 1 BE** · Berechnen Sie den Abstand von P zu E.")
    else:
        st.markdown(
            "**a) 3 BE** · Bestimmen Sie die Koordinaten des Wandpunkts F, der P am nächsten liegt."
        )
        st.markdown(
            "**b) 2 BE** · Berechnen Sie den Abstand zur Wand in Metern. Runden Sie auf Zentimeter."
        )
        st.markdown(
            "**c) 2 BE** · Zeigen Sie, dass die Verbindung zu jedem anderen Wandpunkt länger ist."
        )
    if st.button("Lösung anzeigen", type="primary"):
        st.session_state[reveal_key] = True
reveal = st.session_state.get(reveal_key, False)
with right:
    display_plane(diagram(task, reveal, "m" if mode == AID else "LE"), f"{ACTIVE}:{mode}:{st.session_state[seed_key]}")
if reveal:
    st.subheader("Lösungsweg")
    st.markdown("**1 · Lotgerade aufstellen**")
    st.write(
        "Die Koeffizienten von x, y und z bilden einen Normalenvektor der Ebene. Eine Gerade durch P mit diesem Richtungsvektor steht senkrecht auf E."
    )
    st.latex(rf"g:\ \vec x={sp.latex(p)}+t{sp.latex(n)}")
    st.markdown("**2 · Lotgerade mit der Ebene schneiden**")
    st.write(
        "Setze den Geradenterm in die Ebenengleichung ein. Das Skalarprodukt mit der Normalen ergibt eine Gleichung für t."
    )
    t = sp.Symbol("t")
    from rechenwege import isolate
    st.latex(r"\vec n\cdot(\vec p+t\vec n)=k")
    for row in isolate(n.dot(p) + t * n.dot(n), t, task.k):
        st.latex(row)
    st.markdown("**Lotfußpunkt einsetzen**")
    st.latex(rf"\vec f={sp.latex(p)}+\left({sp.latex(task.parameter)}\right){sp.latex(n)}")
    st.latex(rf"\vec f={sp.latex(p)}+{sp.latex(task.parameter*n)}")
    st.latex(rf"F{coords(task.foot)}")
    st.markdown("**3 · Länge der Lotstrecke berechnen**")
    st.latex(rf"\overrightarrow{{FP}}={sp.latex(p)}-{sp.latex(task.foot)}={sp.latex(p-task.foot)}")
    squares = "+".join(rf"\left({sp.latex(v)}\right)^2" for v in p-task.foot)
    st.latex(rf"d(P,E)=\sqrt{{{squares}}}")
    st.latex(rf"d(P,E)=\sqrt{{{sp.latex((p-task.foot).dot(p-task.foot))}}}={sp.latex(task.distance)}")
    if mode == AID:
        st.write(
            "Der Abstand beträgt rund "
            + f"{float(task.distance):.2f}".replace(".", ",")
            + " m."
        )
        st.markdown("**4 · Kürzeste Verbindung begründen**")
        st.write(
            "Für jeden anderen Wandpunkt Q liegt FQ in der Ebene und ist senkrecht zu PF. Nach Pythagoras gilt daher"
        )
        st.latex(r"|PQ|^2=|PF|^2+|FQ|^2>|PF|^2.")
    st.caption(
        "Eigener Bewertungsvorschlag · "
        + (
            "a) Geradengleichung 1 BE, Normalenrichtung begründen 1 BE. b) Parameter und Lotfuß je 1 BE. c) Abstand 1 BE."
            if mode == FREE
            else "a) Lotgerade, Parameter und Lotfuß je 1 BE. b) Länge 1 BE, gerundeter Wert mit Einheit 1 BE. c) Orthogonalität 1 BE, Schluss mit Pythagoras 1 BE."
        )
    )

with st.expander("Bezug zu deinen Abituraufgaben"):
    st.write(
        "2026 · Teil 1: Senkrechtstellung begründen und auf einer Geraden einen Punkt mit vorgegebenem Ebenenabstand finden (2 + 3 BE)."
    )
    st.write(
        "2024 · Teil 2, Aufgabe 2d: Bei einer Pyramide den Rechenweg für gleiche Abstände zu ihren Flächen geometrisch erklären (5 BE)."
    )
    st.caption(
        "Die App erzeugt eigene Varianten. Die BE dienen der Selbsteinschätzung."
    )

if reveal:
    note_form(topic, mode, st.session_state[seed_key])
