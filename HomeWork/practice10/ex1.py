ACCESS_PIN = 4590

while True:
    entered_pin = int(input("Введите код: "))

    if entered_pin == ACCESS_PIN:
        print("Доступ разрешен")
        break

    print("Ошибка. Попробуйте еще раз")
    continue
