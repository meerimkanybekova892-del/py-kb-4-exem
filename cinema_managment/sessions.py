def add_session(sessions, movies=None, halls=None):
    """Запрашивает данные сеанса, проверяет их и добавляет сеанс в список."""
    movie_title = input("Введите название фильма: ").strip()
    if not movie_title:
        print("Ошибка: название фильма не должно быть пустым.")
        return

    hall_name = input("Введите название или номер зала: ").strip()
    if not hall_name:
        print("Ошибка: зал не должен быть пустым.")
        return

    time_str = input("Введите время сеанса (например, 18:30): ").strip()
    if not time_str:
        print("Ошибка: время сеанса не должно быть пустым.")
        return

    try:
        price = float(input("Введите цену билета: ").replace(",", "."))
    except ValueError:
        print("Ошибка: цена билета должна быть числом.")
        return

    if price <= 0:
        print("Ошибка: цена билета должна быть больше нуля.")
        return

    next_id = max((session["id"] for session in sessions), default=0) + 1
    session = {
        "id": next_id,
        "movie": movie_title,
        "hall": hall_name,
        "time": time_str,
        "price": price,
    }
    sessions.append(session)
    print(f"Сеанс '{movie_title}' в {time_str} (зал: {hall_name}) успешно добавлен.")


def show_sessions(sessions):
    """Выводит список всех сеансов."""
    if not sessions:
        print("Сеансов пока нет.")
        return

    print("Список сеансов:")
    for session in sessions:
        print(
            f"ID {session['id']}: {session['movie']} | "
            f"зал: {session['hall']} | время: {session['time']} | "
            f"цена: {session['price']} сом"
        )