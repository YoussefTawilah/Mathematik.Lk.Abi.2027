import pytest
import sympy as sp
from streamlit.testing.v1 import AppTest
from aufgabenarten import ARTEN, build, next_variant
from geometry import AID, FREE
from syllabus import BUNDLES


@pytest.mark.parametrize("unit", BUNDLES)
@pytest.mark.parametrize("mode", [AID, FREE])
def test_three_kinds(unit, mode):
    prompts = set()
    for seed in range(9):
        task = build(unit, mode, seed)
        assert task.given and task.parts
        prompt, marks, explanation, formula = task.parts[0]
        assert marks > 0 and explanation and formula
        prompts.add(prompt.split()[0])
        assert next_variant(seed) % 3 == (seed + 1) % 3
    assert len(prompts) == 3


@pytest.mark.parametrize("unit", ["1.13", "2.9", "3.3"])
def test_cycle_in_app(unit):
    app = AppTest.from_file("app.py").run()
    group = unit.split(".")[0]
    app.selectbox(key="group").select(group).run()
    app.selectbox(key=f"bundle:{group}").select(unit).run()
    kinds = []
    for _ in range(4):
        assert not app.exception
        kinds.append(next(c.value for c in app.caption if c.value in ARTEN))
        assert not any(h.value == "Lösungsweg" for h in app.subheader)
        next(b for b in app.button if b.label == "Lösung anzeigen").click().run()
        assert any(h.value == "Lösungsweg" for h in app.subheader)
        next(b for b in app.button if b.label == "Neue Aufgabe").click().run()
    assert len(set(kinds[:3])) == 3 and kinds[0] == kinds[3]


@pytest.mark.parametrize("unit", [u for u in BUNDLES if u != "1.13"])
def test_inverse_unique_in_domain(unit):
    from aufgabenarten import analysis_models, geometry_models, probability_models

    model = {"1": analysis_models, "2": geometry_models, "3": probability_models}[
        unit.split(".")[0]
    ]
    a, b = sp.Integer(3), sp.Integer(4)
    _, _, _, expr, _, _, _ = model(unit, a, b)
    (t,) = expr.free_symbols
    solutions = sp.solve(expr - expr.subs(t, a), t)
    if unit in ("3.5", "3.6", "3.7"):
        solutions = [v for v in solutions if 0 < v <= 20 * b]
    assert solutions == [a]


def test_mixed_training_with_previous_course_ui_in_memory(monkeypatch):
    from types import ModuleType
    import sys

    cached = ModuleType("course_ui")
    def previous_lesson(group, topic, build, show_title=True):
        raise AssertionError("Mixed training called the old single-topic screen")
    cached.course_lesson = previous_lesson
    monkeypatch.setitem(sys.modules, "course_ui", cached)
    app = AppTest.from_file("app.py").run()
    assert not app.exception
    for label in ("Neue Aufgabe", "Lösung anzeigen"):
        next(button for button in app.button if button.label == label).click().run()
        assert not app.exception


@pytest.mark.parametrize("unit", BUNDLES)
def test_graph_visible_before_solution_in_each_mode(unit):
    for seed in range(3):
        task = build(unit, FREE, seed)
        visible_visual = task.visual is not None and not task.visual_after_solution
        assert visible_visual or any(not hidden for hidden, _ in task.figures)
