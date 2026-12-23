non_neg_total = 0
# Стартуем с 1 - нейтральный множитель для накопления произведения
running_product = 1

# Ровно 10 шагов ввода (от 1 до 10 включительно)
for _ in range(1, 11):
    item_value = int(input("Укажите целое число: "))

    # Учитываем ноль и положительные значения
    if item_value >= 0:
        running_product *= item_value
        non_neg_total += 1

if non_neg_total > 0:
    print(f"Подходящих чисел найдено: {non_neg_total}")
    print(f"Итоговое произведение: {running_product}")
else:
    print("NO")
