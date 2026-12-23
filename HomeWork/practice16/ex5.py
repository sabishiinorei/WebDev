text_buf = input("Введите стартовую строку: ")

# Наращиваем строку, пока её длина не дойдёт до 10 символов
while len(text_buf) < 10:
    current_len = len(text_buf)

    # Проверяем кратность длины через остаток от деления
    if current_len % 4 == 0:
        text_buf += "x"
    elif current_len % 5 == 0:
        text_buf += "y"
    else:
        # По условию запасной символ добавляется перед строкой
        text_buf = "z" + text_buf

# Финальный префикс-метка после завершения цикла
text_buf = "@" + text_buf
print(f"Итоговая строка: {text_buf}")
