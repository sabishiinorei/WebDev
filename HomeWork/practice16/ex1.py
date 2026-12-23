# Преобразуем ввод в целое число, чтобы работать с цифрами арифметически
target_number = int(input("Укажите целое число для перемножения цифр: "))

# Нейтральный элемент для умножения - единица, а не ноль
digit_product = 1

# Пока остаются цифры, берём последнюю и отбрасываем её
while target_number > 0:
    last_digit = target_number % 10
    digit_product *= last_digit
    target_number //= 10

print(f"Результат перемножения цифр: {digit_product}")
