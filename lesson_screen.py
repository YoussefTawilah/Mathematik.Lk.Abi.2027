import streamlit as st
from rechenwege import formula_rows
from geometry import AID, FREE
from lernplots import draw
from learning_ui import note_form
from transfer import new_seed
from plot_style import fixed_chart


def mixed_lesson(group, unit, heading):
    from aufgabenarten import ARTEN, MIX, build, next_variant

    def generate(_, mode, seed):
        return build(unit, mode, seed)

    render_lesson(group, f"{heading} · {MIX}", generate, False, next_variant, ARTEN)


def render_lesson(group, topic, build, show_title=True, advance=new_seed, kind_labels=()):
    if show_title:
        st.title(topic)
    mode = st.radio("Übungsbereich", [FREE, AID], horizontal=True, key="mode")
    sessions = st.session_state.setdefault("basics_sessions", {})
    key = (topic, mode)
    if key not in sessions:
        sessions[key] = (new_seed(), False)
    seed, reveal = sessions[key]
    task = build(topic, mode, seed)
    if st.button("Neue Aufgabe"):
        old = (task.given, str(task.parts))
        for _ in range(32):
            if (task.given, str(task.parts)) != old:
                break
            seed = advance(seed)
            task = build(topic, mode, seed)
        reveal = False
        sessions[key] = (seed, reveal)
    if kind_labels:
        st.caption(kind_labels[seed % len(kind_labels)])
    st.subheader(f"Aufgabe · {sum(p[1] for p in task.parts)} BE")
    st.latex(task.given)
    for i, (prompt, marks, _, _) in enumerate(task.parts):
        st.markdown(f"**{chr(97 + i)}) {marks} BE** · {prompt}")
    if st.button("Lösung anzeigen", type="primary"):
        reveal = True
        sessions[key] = (seed, reveal)
    fig = task.plot(reveal)
    if getattr(task, "visual", None) is not None and (reveal or not getattr(task, "visual_after_solution", False)):
        draw(task.visual, f"{topic}:{mode}:{seed}", reveal)
    elif fig.data:
        if (
            topic.startswith(("1.6.7 ", "1.6.16 "))
            or topic == "Bestand aus Änderungsrate"
        ):
            x_label, y_label = "t (min)", "Änderungsrate (L/min)"
        elif topic.startswith("1.6.14 "):
            x_label, y_label = "t (s)", "Geschwindigkeit (m/s)"
        else:
            x_label, y_label = ("x", "y") if group == "Analysis" else (None, None)
        if getattr(task,"axis_titles",()):
            x_label,y_label=task.axis_titles
        fig.update_xaxes(title_text=x_label)
        fig.update_yaxes(title_text=y_label)
        fixed_chart(fig, f"graph:{topic}:{mode}:{seed}")
    if reveal:
        st.subheader("Lösungsweg")
        for i, (_, marks, why, formula) in enumerate(task.parts):
            st.markdown(f"**Teil {chr(97 + i)} · {marks} BE**")
            st.write(why)
            for step, row in enumerate(formula_rows(formula), 1):
                st.caption(f"Schritt {step}")
                st.latex(row)
        st.caption("Eigene Übungsaufgabe und BE-Verteilung.")
        note_form(topic, mode, seed, reference=task.parts[0][2])
