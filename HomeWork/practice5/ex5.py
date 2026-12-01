amount = int(input("Введите сумму: "))
banknotes = (5000, 2000, 1000, 500, 200, 100)

for bill in banknotes:
    print(f"{bill} руб:", amount // bill)
    amount %= bill