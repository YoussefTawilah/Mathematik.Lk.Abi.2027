import pytest
import numpy as np
from syllabus import TARGET, OUTLINE
from teilgebiete import build
from geometry import AID, FREE


def test_outline():
    assert list(OUTLINE) == ["1", "2", "3"]
    assert [sum(map(len, units.values())) for units in OUTLINE.values()] == [58, 29, 33]


@pytest.mark.parametrize("number", [n for n, target in TARGET.items() if n == target])
def test_new_lessons(number):
    variants = set()
    for seed in range(6):
        task = build(number, FREE if seed % 2 else AID, seed)
        assert task.given and task.parts
        assert all(m > 0 and why and formula for _, m, why, formula in task.parts)
        variants.add((task.given, str(task.parts)))
    assert len(variants) > 1


def test_graphical_inverse():
    task = build("1.4.10", FREE, 6)
    (d,) = task.plot(False).data
    _, f = task.plot(True).data
    np.testing.assert_allclose(np.gradient(f.y, f.x, edge_order=2), d.y, atol=0.01)


def test_integral_variants_change_sign():
    from oberstufe import analysis
    from sympy import sign

    signs = set()
    for seed in range(40):
        task = analysis("Bestimmtes Integral", AID, seed)
        (graph,) = task.plot(False).data
        signed_area = (graph.y[0] + graph.y[-1]) * (graph.x[-1] - graph.x[0]) / 2
        signs.add(sign(round(float(signed_area), 8)))
    assert signs == {-1, 0, 1}


def test_normal_probabilities_vary():
    from oberstufe import statistics
    from statistics import NormalDist

    results = set()
    for seed in range(10):
        task = statistics("Intervallwahrscheinlichkeit", AID, seed)
        curve, area = task.plot(True).data
        mu = (curve.x[0] + curve.x[-1]) / 2
        sigma = (curve.x[-1] - mu) / 4
        model = NormalDist(mu, sigma)
        prob = model.cdf(area.x[-1]) - model.cdf(area.x[0])
        assert task.parts[0][-1].endswith(f"{prob:.4f}")
        results.add(round(prob, 4))
    assert len(results) > 2


def test_every_leaf_has_a_distinct_explanation():
    from syllabus import EXPLANATIONS
    assert set(TARGET) == set(EXPLANATIONS)
    assert len(set(EXPLANATIONS.values())) == len(TARGET)
    for explanation in EXPLANATIONS.values():
        assert explanation.count("$") % 2 == 0


def test_bundled_topics_cover_the_exercises():
    from syllabus import BUNDLES
    assert list(BUNDLES) == [f"{group}.{i}" for group, n in [(1,25),(2,14),(3,12)] for i in range(1,n+1)]
    assert {goal for _,goals,_ in BUNDLES.values() for goal in goals} == set(TARGET)
    for _, _, text in BUNDLES.values():
        assert text.startswith("- ") and "\n- " in text
        assert "**Kleines Rechenbeispiel**" in text and text.count("$") % 2 == 0
