price_list = list(
    map(int, input("Перечислите цены товаров через пробел: ").split())
)

# От меньшего к большему
ascending_prices = sorted(price_list)

# От большего к меньшему
descending_prices = sorted(price_list, reverse=True)

# Неизменённый ввод
initial_order = price_list.copy()

# Разворот без учёта значений
reversed_order = price_list[::-1]

print(f"От дешёвых к дорогим: {ascending_prices}")
print(f"От дорогих к дешёвым: {descending_prices}")
print(f"Как было введено: {initial_order}")
print(f"В обратном порядке: {reversed_order}")
