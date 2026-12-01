def add_hall(halls):
    """Запрашивает данные зала, проверяет их и добавляет зал в список."""
    name = input("Введите название зала: ").strip()
    if not name:
        print("Ошибка: название зала не должно быть пустым.")
        return

    try:
        rows = int(input("Введите количество рядов: "))
        seats_per_row = int(input("Введите количество мест в каждом ряду: "))
    except ValueError:
        print("Ошибка: количество рядов и мест должно быть целым числом.")
        return

    if rows <= 0 or seats_per_row <= 0:
        print("Ошибка: количество рядов и мест должно быть положительным числом.")
        return

    next_id = max((hall["id"] for hall in halls), default=0) + 1
    hall = {
        "id": next_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row,
    }
    halls.append(hall)
    print(f"Зал '{name}' успешно добавлен.")


def show_halls(halls):
    """Выводит список залов и их вместимость."""
    if not halls:
        print("Залов пока нет.")
        return

    print("Список залов:")
    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(
            f"ID {hall['id']}: {hall['name']} | "
            f"рядов: {hall['rows']}, мест в ряду: {hall['seats_per_row']}, "
            f"вместимость: {capacity} мест"
        )