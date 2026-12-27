import json
from pathlib import Path      # подкл класс path для удобной работы с путями к файлам 

#путь к файлу сохранения по умолчанию
DEFAULT_SAVE_PATH = Path("museum_save.json")

#сохранение на диск 
def save_state(state, path=DEFAULT_SAVE_PATH):
    target = Path(path)
    payload = {
        "current_hall": state["current_hall"],
        "alarm_level": state["alarm_level"],
        "inventory": list(state["inventory"]),
        "found_items": list(state["found_items"]),
    }

# превращает словарь в читаемый с кирил и отступами и пишет в utf-8
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return target    # возвращение пути к заптсанному файлу 


# читает сохранинение  обратно и проверяет что файл не сломан по структуре
def load_state(path=DEFAULT_SAVE_PATH):
    source = Path(path)
    raw = source.read_text(encoding="utf-8") #чткние сод файл как текст в utf-8
    data = json.loads(raw)

    required_keys = {"current_hall", "alarm_level", "inventory", "found_items"}
    if not isinstance(data, dict) or not required_keys.issubset(data.keys()):
        raise ValueError("Некорректный формат файла сохранения museum_save.json")

    if not isinstance(data["alarm_level"], int) or isinstance(data["alarm_level"], bool):
        raise ValueError("Поле alarm_level должно быть целым числом")
# сбор и возращение словаря состояния с копиями списков 
    return {
        "current_hall": data["current_hall"],
        "alarm_level": data["alarm_level"],
        "inventory": list(data["inventory"]),
        "found_items": list(data["found_items"]),
    }