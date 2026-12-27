from museum import (
    alarm_warnings,
    available_actions,
    collect_item,
    count_visited,
    create_state,
    describe,
    hall_alarm_levels,
    hall_items,
    halls,
    high_alarm_halls,
    not_visited_halls,
    uncollected_halls,
    upper_halls,
    visit,
    visited,
)
from storage import DEFAULT_SAVE_PATH, load_state, save_state

#сводка по текущему состоянию
def print_status(state):
    hall = state["current_hall"]
    visit(visited, hall)
    print(f"\nЗал: {hall} | Тревога: {state['alarm_level']} | Посещено: {count_visited(visited)}")
    print(describe(hall))
    print("Инвентарь:", state["inventory"])
    print("Найденные предметы:", state["found_items"])
    print("Доступные действия:", available_actions(hall, state["inventory"], state["alarm_level"]))

#запускает цикл игры
def run_cli():
    state = create_state()   #стартовое состояние 
    print("Залы:", upper_halls(halls))

    while True:
        print_status(state)  #обнов сводку
        cmd = input("\nКоманда (move / take / warnings / status_lists / save / load / exit): ").strip().lower()

        if cmd == "move":
            target = input(f"Куда перейти {halls}: ").strip()
            if target in halls:
                state["current_hall"] = target
                state["alarm_level"] = hall_alarm_levels.get(target, state["alarm_level"])
            else:
                print("Неизвестный зал.")

        elif cmd == "take":
            print("Предметы в зале:", hall_items.get(state["current_hall"], []))
            item = input("Какой предмет взять: ").strip()
            if collect_item(state, item):
                print(f"Взят предмет: {item}")
            else:
                print("Предмет недоступен в этом зале.")

        elif cmd == "warnings":
            warnings = alarm_warnings(hall_alarm_levels, threshold=4)
            if warnings:
                for line in warnings:
                    print(line)
            else:
                print("Предупреждений нет.")

        #сводка генераторов
        elif cmd == "status_lists":
            print("Залы с неподобранными предметами:", uncollected_halls(hall_items, state["found_items"]))
            print("Залы с высокой тревогой:", high_alarm_halls(hall_alarm_levels, threshold=4))
            print("Не посещены:", not_visited_halls(halls, visited))

            #сохранения
        elif cmd == "save":
            path = save_state(state, DEFAULT_SAVE_PATH)
            print(f"Сохранено в {path}")

            #загрузка
        elif cmd == "load":
            try:  # защитный блок 
                state = load_state(DEFAULT_SAVE_PATH)
                print("Состояние загружено.")
            except (OSError, ValueError, KeyError) as exc:
                print(f"Ошибка загрузки: {exc}")
        elif cmd == "exit":
            break
        else:
            print("Неизвестная команда.")

# звщита от случайного запуска консоли при импорте main
if __name__ == "__main__":
    run_cli()

