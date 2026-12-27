import pytest

from museum import (
    alarm_warnings,
    available_actions,
    hall_alarm_levels,
    hall_items,
    high_alarm_halls,
    uncollected_halls,
)

# проверка залов где остался хотя бы один не найденный предмет 
@pytest.mark.parametrize(
    "found_items,expected",
    [
        ([], ["foyer", "sculpture", "painting", "archive"]),
        (["badge", "flashlight"], ["sculpture", "painting", "archive"]),
        (["badge", "flashlight", "catalog_note", "master_key", "ledger"], []),
    ],
)
def test_uncollected_halls_parametrized(found_items, expected):
    assert uncollected_halls(hall_items, found_items) == expected 
    #сверяем список залов с остатками 


#проверка порога тревоги. при повышении тревоги опасных залов меньше 
@pytest.mark.parametrize(
    "threshold,expected",
    [
        (5, ["archive"]),
        (4, ["painting", "archive"]),
        (2, ["sculpture", "painting", "archive"]),
    ],
)
def test_high_alarm_halls_parametrized(threshold, expected):
    assert high_alarm_halls(hall_alarm_levels, threshold=threshold) == expected


# проверка подсказки take 
@pytest.mark.parametrize(
    "hall,inventory,alarm_level,expected_take",
    [
        ("foyer", [], 1, True),
        ("foyer", ["badge", "flashlight"], 1, False),
        ("archive", ["ledger"], 5, False),
    ],
)
def test_available_actions_parametrized(hall, inventory, alarm_level, expected_take):
    actions = available_actions(hall, inventory, alarm_level)#список доступных действий 
    assert ("take" in actions) is expected_take   #take как bool


# проверка числа строк предупрежд для разных словарей тревоги 
@pytest.mark.parametrize(
    "alarm_map,threshold,expected_count",
    [
        ({"foyer": 1, "sculpture": 2}, 4, 0),
        ({"foyer": 1, "archive": 5}, 4, 1),
        ({"painting": 4, "archive": 5}, 4, 2),
    ],
)
def test_alarm_warnings_parametrized(alarm_map, threshold, expected_count):
    warnings = alarm_warnings(alarm_map, threshold=threshold)# формирует строки пред
    assert len(warnings) == expected_count  # сверяет кол во пред


# при низких уровнях тревоги пред быть не долдно 
def test_alarm_warnings_not_triggered_at_low_alarm():
    low_alarm_map = {"foyer": 1, "sculpture": 2, "painting": 3}
    assert alarm_warnings(low_alarm_map, threshold=4) == []