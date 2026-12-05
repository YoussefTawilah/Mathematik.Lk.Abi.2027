import pytest
import sympy as sp

from aufgabenarten import analysis_models, geometry_models, probability_models
from rechenwege import formula_rows, isolate, setup_rows
from syllabus import BUNDLES


@pytest.mark.parametrize("unit", [u for u in BUNDLES if u != "1.13"])
def test_inverse_steps_reach_original_parameter(unit):
    factory = {"1": analysis_models, "2": geometry_models, "3": probability_models}[unit[0]]
    for a, b in [(2, 8), (8, 2), (3, 3)]:
        a, b = sp.Integer(a), sp.Integer(b)
        expr = factory(unit, a, b)[3]
        t, = expr.free_symbols
        assert setup_rows(unit, b)
        assert isolate(expr, t, expr.subs(t, a))[-1] == f"t={a}"


def test_division_is_written_on_both_sides():
    t = sp.Symbol("t", positive=True)
    assert isolate(3*t+2, t, sp.Integer(14))[-2:] == [
        r"\frac{3 t}{3}=\frac{12}{3}", "t=4"
    ]
    table = r"\begin{array}{cc}x&y\\1&2\end{array}"
    assert formula_rows(table) == [table]
