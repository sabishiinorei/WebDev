capacity = int(input("Укажите вместимость рюкзака (шт.): "))
item_values = list(map(int, input("Перечислите ценности вещей через пробел: ").split()))

# Упорядочиваем значения от большего к меньшему
item_values.sort(reverse=True)

selected_sum = 0
for slot in range(capacity):
    if slot < len(item_values) and item_values[slot] > 0:
        selected_sum += item_values[slot]

print(f"Итоговый набор потянет на {selected_sum}")
