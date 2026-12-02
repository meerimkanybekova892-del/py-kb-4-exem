def add_booking(bookings, sessions=None):
    """Создаёт бронь билетов, проверяет данные и добавляет её в список."""
    customer_name = input("Введите имя клиента: ").strip()
    if not customer_name:
        print("Ошибка: имя клиента не должно быть пустым.")
        return

    session_info = input("Введите название фильма или ID сеанса: ").strip()
    if not session_info:
        print("Ошибка: укажите сеанс.")
        return

    try:
        tickets = int(input("Введите количество билетов: "))
        ticket_price = float(input("Введите цену одного билета: ").replace(",", "."))
    except ValueError:
        print("Ошибка: количество билетов должно быть целым числом, а цена — числом.")
        return

    if tickets <= 0 or ticket_price <= 0:
        print("Ошибка: количество билетов и цена должны быть больше нуля.")
        return

    next_id = max((booking["id"] for booking in bookings), default=0) + 1
    total_price = round(tickets * ticket_price, 2)
    booking = {
        "id": next_id,
        "customer": customer_name,
        "session": session_info,
        "tickets": tickets,
        "total_price": total_price,
    }
    bookings.append(booking)
    print(f"Бронь #{next_id} на имя '{customer_name}' ({tickets} билет(ов), сумма: {total_price}) оформлена.")


def show_bookings(bookings):
    """Выводит список всех активных броней."""
    if not bookings:
        print("Броней пока нет.")
        return

    print("Список броней:")
    for booking in bookings:
        print(
            f"ID {booking['id']}: {booking['customer']} | "
            f"сеанс: {booking['session']} | билетов: {booking['tickets']} | "
            f"сумма: {booking['total_price']}"
        )