temp = float(input("Введите температуру: "))
systolic = int(input("Введите верхнее давление: "))
pulse = int(input("Введите пульс: "))

critical = (
    temp < 35 or temp > 38
    or systolic < 105 or systolic > 140
    or pulse < 55 or pulse > 110
)

mild = (
    (35 <= temp < 36) or (37 < temp <= 38)
    or (105 <= systolic < 110) or (130 < systolic <= 140)
    or (55 <= pulse < 60) or (100 < pulse <= 110)
)

if critical:
    status = "Требуется врач"
elif mild:
    status = "Лёгкое недомогание"
else:
    status = "Нормальное состояние"

print("Результат:", status)