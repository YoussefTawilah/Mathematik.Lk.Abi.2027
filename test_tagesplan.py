from datetime import timedelta

from wochenplan import START, EXAM, day_entry
from teilgebiete import build
from geometry import FREE


def test_each_calendar_day_has_an_assignment_or_rest():
    day = START
    while day <= EXAM:
        duration, assignment = day_entry(day)
        assert duration and assignment
        day += timedelta(days=1)
    assert day_entry(EXAM)[0] == "Prüfung"


def test_graph_and_tree_solutions_match_prompt():
    assert "S_{f'}" in build("1.4.10", FREE, 3).parts[0][-1]
    assert build("3.1.3", FREE, 3).parts[0][-1].count("P(") == 6
