print('\t------Магазин "Егорка"------\n\t---Прайс-лист товаров---\n')

item_prices = [1500, 500, 2000, 3500, 1000, 4500]

print("-Самый дорогой товар стоит:", max(item_prices), "руб.")
print("-Самый дешёвый товар:", min(item_prices), "руб.")
print("-Сумма всех товаров:", sum(item_prices), "руб.")

avg_price = sum(item_prices) / len(item_prices)
print(f"-Средняя цена всех товаров: {avg_price:.2f} руб.\n")
print("\t------Спасибо за внимание------")