order_state = input("Введите статус заказа: ").strip().lower()

order_info = {
    "pending": ("В ожидании 🕒", "Заказ принят и ждет обработки", "1-2 дня"),
    "processing": ("В обработке ⚙️", "Заказ собирают на складе", "1-3 дня"),
    "shipped": ("Отправлено 🚚", "Ваш заказ находится в пути к вам", "2-5 дней"),
    "delivered": ("Доставлено 📦", "Заказ успешно доставлен", "0 дней"),
    "cancelled": ("Отменено ❌", "Заказ был отменен", "-"),
}

match order_state:
    case "pending" | "processing" | "shipped" | "delivered" | "cancelled":
        title, desc, eta = order_info[order_state]
        print(f"Статус: {title}")
        print(f"Описание: {desc}")
        print(f"Примерное время: {eta}")
    case _:
        print("Ошибка: Неизвестный статус")
        print("Доступные статусы: pending, processing, shipped, delivered, cancelled")