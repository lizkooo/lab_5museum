from museum import (
    collect_item,
    count_visited,
    create_state,
    describe,
    halls,
    not_visited_halls,
    visit,
)
# убежд что зал добовляеться в множество 
def test_visit():
    seen = set()
    visit(seen, "foyer")
    assert "foyer" in seen


def test_count_visited():
    seen = {"foyer", "archive"}
    assert count_visited(seen) == 2

def test_describe():
    assert "скульптур" in describe("sculpture").lower()

#провр что вернуться остальные три зала в том же порядке 
def test_not_visited():
    seen = {"foyer"}
    assert not_visited_halls(halls, seen) == ["sculpture", "painting", "archive"]

def test_collect_item():
    state = create_state(current_hall="foyer")
    assert collect_item(state, "badge") is True
    assert "badge" in state["inventory"]
    assert "badge" in state["found_items"]
    assert collect_item(state, "ledger") is False