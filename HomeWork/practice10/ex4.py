checkout_total = 0

while True:
    item_cost = int(input("Укажите цену позиции (0 для завершения): "))

    if item_cost < 0:
        print("Некорректное значение: цена не может быть отрицательной.")
        continue

    if item_cost == 0:
        break

    checkout_total += item_cost

if checkout_total > 1000:
    checkout_total *= 0.9

print(f"Итого к оплате с учётом условий: {checkout_total}")
