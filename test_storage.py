import json
import pytest

from museum import create_state
from storage import load_state, save_state


# проверка сохранения и загрузки для всех уровней тревоги во времннной папке tmp_path
@pytest.mark.parametrize("alarm_level", [1, 2, 3, 4, 5])# запуск теста 5 раз подста в алврм ч от 1 до 5 
def test_save_and_load_parametrized_alarm(tmp_path, alarm_level):
    save_file = tmp_path / "museum_save.json"
    state = create_state(
        current_hall="painting",
        alarm_level=alarm_level,
        inventory=["flashlight"],
        found_items=["flashlight", "badge"],
    )

    save_state(state, save_file)  #запист JSON во времннный файл
    loaded = load_state(save_file)

    assert loaded == state  # проверка на то что после цикла файлы не исказились


# проверяет отказ при загрузке поврежденного файла 
def test_load_corrupted_binary_file_raises(tmp_path):
    bad_file = tmp_path / "museum_save.json"
    bad_file.write_bytes(b"\xff\xfe\x00\x01\x89PNG\r\n")

    with pytest.raises((UnicodeDecodeError, json.JSONDecodeError, ValueError)):
        load_state(bad_file)