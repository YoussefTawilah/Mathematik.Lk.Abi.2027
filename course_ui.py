import streamlit as st
from geometry import AID, FREE
from learning_ui import note_form
from oberstufe import PLAN, analysis, statistics
from transfer import new_seed
from view3d import integer_axes


def course_lesson(group):
    units = PLAN[group]
    unit = st.sidebar.selectbox(
        "Kompetenz im Fachlehrplan", list(units), key=f"unit:{group}"
    )
    topic = st.sidebar.radio(
        "Teilkompetenz üben", units[unit], key=f"topic:{group}:{unit}"
    )
    st.caption(f"{group} · {unit}")
    st.title(topic)
    mode = st.radio("Übungsbereich", [FREE, AID], horizontal=True, key="mode")
    sessions = st.session_state.setdefault("basics_sessions", {})
    key = (topic, mode)
    build = analysis if group == "Analysis" else statistics
    if key not in sessions:
        sessions[key] = (new_seed(), False)
    seed, reveal = sessions[key]
    task = build(topic, mode, seed)
    if st.button("Neue Aufgabe"):
        old = (task.given, str(task.parts))
        while (task.given, str(task.parts)) == old:
            seed = new_seed(seed)
            task = build(topic, mode, seed)
        reveal = False
        sessions[key] = (seed, reveal)
    st.subheader(f"Aufgabe · {sum(p[1] for p in task.parts)} BE")
    st.latex(task.given)
    for i, (prompt, marks, _, _) in enumerate(task.parts):
        st.markdown(f"**{chr(97 + i)}) {marks} BE** · {prompt}")
    if st.button("Lösung anzeigen", type="primary"):
        reveal = True
        sessions[key] = (seed, reveal)
    fig = task.plot(reveal)
    if fig.data:
        integer_axes(fig)
        fig.update_xaxes(
            title_text="t (min)"
            if topic == "Bestand aus Änderungsrate"
            else "x"
            if group == "Analysis"
            else None
        )
        fig.update_yaxes(
            title_text="Zufluss (L/min)"
            if topic == "Bestand aus Änderungsrate"
            else "y"
            if group == "Analysis"
            else None
        )
        st.plotly_chart(fig, width="stretch", key=f"graph:{topic}:{mode}:{seed}")
    if reveal:
        st.subheader("Lösungsweg")
        for i, (_, marks, why, formula) in enumerate(task.parts):
            st.markdown(f"**Teil {chr(97 + i)} · {marks} BE**")
            st.write(why)
            if formula:
                st.latex(formula)
        st.caption("Eigene Übungsaufgabe und BE-Verteilung.")
        note_form(topic, mode, seed, reference=task.parts[0][2])
