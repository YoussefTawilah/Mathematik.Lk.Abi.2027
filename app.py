from transfer import new_seed, NEW, distance_exam, equal_distance

import streamlit as st
import sympy as sp

from learning_ui import EXAM, lesson, note_form, tracker, render_exercise
from oberstufe import PLAN as COURSE_PLAN
from course_ui import course_lesson
from catalog import ACTIVE, GROUPS
from curriculum import PLAN, BASE, location
from view3d import show
from figure import diagram
from geometry import AID, FREE, generate


def coords(v):
    return r"\left(" + r"\mid ".join(sp.latex(a) for a in v) + r"\right)"


st.set_page_config(page_title="Mathe-LK · Abitur 2027", layout="wide")
st.sidebar.title("Mathe-LK · Abitur 2027")
TRACKER = "Fehler-Tracker"
if "retry" in st.session_state:
    topic, mode, seed = st.session_state.pop("retry")
    if topic == EXAM:
        group = EXAM
    elif any(topic in leaves for units in COURSE_PLAN.values() for leaves in units.values()):
        group, unit = next((g, u) for g, units in COURSE_PLAN.items() for u, leaves in units.items() if topic in leaves)
        st.session_state[f"unit:{group}"] = unit
        st.session_state[f"topic:{group}:{unit}"] = topic
    else:
        group, unit = location(topic)
        st.session_state[f"unit:{group}"] = unit
        if topic not in PLAN[group][unit]:
            st.session_state["old_leaf"] = topic
        st.session_state[f"topic:{group}:{unit}"] = topic
    st.session_state["group"] = group
    st.session_state["mode"] = mode
    st.session_state.setdefault("basics_sessions", {})[(topic, mode)] = (seed, False)
    if topic == ACTIVE:
        st.session_state[f"seed_{mode}"] = seed
        st.session_state[f"reveal_{mode}"] = False

st.session_state.setdefault("group", "Geraden und Ebenen")
group = st.sidebar.selectbox(
    "Themengebiet oder Training", [*COURSE_PLAN, *GROUPS, EXAM, TRACKER], key="group"
)
st.sidebar.markdown(
    "[Fachlehrplan Sachsen-Anhalt · 2022](https://www.bildung-lsa.de/files/b45de329c361a40a2f0a7211902d5815/FLP_Mathe_Gym_010822_swd.pdf)"
)
if group == TRACKER:
    tracker()
    st.stop()
if group == EXAM:
    st.title(EXAM)
    st.write(
        "Hilfsmittelfrei übst du eine kurze Aufgabe mit 5 BE. Mit Hilfsmitteln bearbeitest du eine zusammenhängende Modellaufgabe mit 20 BE."
    )
    lesson(EXAM)
    st.stop()
if group in COURSE_PLAN:
    course_lesson(group)
    st.stop()
units = PLAN[group]
unit_key = f"unit:{group}"
st.session_state.setdefault(
    unit_key,
    location(ACTIVE)[1] if group == "Geraden und Ebenen" else next(iter(units)),
)
unit = st.sidebar.selectbox("Kompetenz im Fachlehrplan", list(units), key=unit_key)
topics = list(units[unit])
old_leaf = st.session_state.get("old_leaf")
if old_leaf and location(old_leaf) == (group, unit) and old_leaf not in topics:
    topics.append(old_leaf)
st.caption(f"{group} · {unit}")
topic_key = f"topic:{group}:{unit}"
if unit == "Abstände berechnen":
    topic = st.radio("Welchen Abstand möchtest du üben?", topics, horizontal=True, key=topic_key)
else:
    topic = st.sidebar.radio("Teilkompetenz üben", topics, key=topic_key)
st.title(topic)
if topic == BASE.get(topic, topic):
    st.write(GROUPS[group][topic])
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
left, right = st.columns([1, 1])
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
    show(diagram(task, reveal), f"{ACTIVE}:{mode}:{st.session_state[seed_key]}")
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
    st.latex(
        rf"\vec n\cdot(\vec p+t\vec n)=k\quad\Rightarrow\quad {sp.latex(n.dot(p) + t * n.dot(n))}={task.k}\quad\Rightarrow\quad t={sp.latex(task.parameter)}"
    )
    st.latex(
        rf"\vec f=\vec p+\left({sp.latex(task.parameter)}\right)\vec n\quad\Rightarrow\quad F{coords(task.foot)}"
    )
    st.markdown("**3 · Länge der Lotstrecke berechnen**")
    st.latex(
        rf"d(P,E)=\|\vec p-\vec f\|=\left\|{sp.latex(p - task.foot)}\right\|={sp.latex(task.distance)}"
    )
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
