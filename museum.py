halls = ["foyer", "sculpture", "painting", "archive"]

descriptions = {
    "foyer": "Главный холл с ночной подсветкой и постом охраны.",
    "sculpture": "Зал скульптур с мраморными статуями в полумраке.",
    "painting": "Галерея живописи с портретами и пейзажами.",
    "archive": "Тихий архивный зал со старинными каталогами.",
}

hall_items = {
    "foyer": ["badge", "flashlight"],
    "sculpture": ["catalog_note"],
    "painting": ["master_key"],
    "archive": ["ledger"],
}

hall_alarm_levels = {
    "foyer": 1,
    "sculpture": 2,
    "painting": 4,
    "archive": 5,
}

visited = set()

def visit(visited_halls, hall):    #отмкечает зал как посещенный 
    visited_halls.add(hall)
    return visited_halls

def count_visited(visited_halls):   #сколько уникальных залов обошли 
    return len(visited_halls)

def describe(hall):                     #текстовое опис зала
    return descriptions.get(hall, "Неизвестный зал.")

def upper_halls(hall_list):              #перевод назв залов в верх регистр (ген списка)
    return [h.upper() for h in hall_list]

def not_visited_halls(hall_list, visited_halls):       #залв в которых еще не был
    return [h for h in hall_list if h not in visited_halls]

#начальный словарь состояния смены 
def create_state(current_hall="foyer", alarm_level=1, inventory=None, found_items=None):
    return {
        "current_hall": current_hall,
        "alarm_level": alarm_level,
        "inventory": list(inventory) if inventory is not None else [],
        "found_items": list(found_items) if found_items is not None else [],
    }

# подобрать предмет в текущем зале 
def collect_item(state, item):
    items_here = hall_items.get(state["current_hall"], [])
    if item not in items_here:
        return False
    if item not in state["inventory"]:
        state["inventory"].append(item)
    if item not in state["found_items"]:
        state["found_items"].append(item)
    return True

def uncollected_halls(all_items_map, found_items):  # залы в которых еще ре все собранно
    found_set = set(found_items)
    return [
        hall
        for hall, items in all_items_map.items()
        if any(item not in found_set for item in items)
    ]

def high_alarm_halls(alarm_map, threshold=4): #залы с опасной тревогой 
    return [
        hall
        for hall, level in alarm_map.items()
        if level >= threshold
    ]

#каккие команды уместно показ в текущую сек исходя из определеных факторов
def available_actions(current_hall, inventory, alarm_level):
    actions = ["move", "inspect", "save", "load"]
    if any(item not in inventory for item in hall_items.get(current_hall, [])):
        actions.append("take")
    if alarm_level >= 3:
        actions.append("reset_alarm")
    return actions

#генератор предупреждений  о высокой тревоге 
def alarm_warnings(alarm_map, threshold=4):
    return [
        f"ВНИМАНИЕ: в зале '{hall}' высокий уровень тревоги ({level})"
        for hall, level in alarm_map.items()
        if level >= threshold
    ]