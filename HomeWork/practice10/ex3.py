peak_value = 0

while True:
    current_value = int(input("Введите натуральное число (0 — стоп): "))

    if current_value == 0:
        break

    if current_value > peak_value:
        peak_value = current_value

print("Максимум среди введённых значений:", peak_value)
