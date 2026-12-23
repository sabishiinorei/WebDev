# Берём заведомо малую границу для поиска максимума среди отрицательных
best_negative = -10**9
negative_sum = 0
negative_count = 0

# Ровно 10 чисел на входе
for _ in range(10):
    val = int(input("Введите целое число: "))

    if val < 0:
        negative_sum += val
        negative_count += 1
        if val > best_negative:
            best_negative = val

print(f"Сумма отрицательных: {negative_sum}")
print(best_negative if negative_count > 0 else "NO")
