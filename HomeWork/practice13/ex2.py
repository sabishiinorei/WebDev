row_count = int(input("Введите количество строк: "))
all_chars = []

for _ in range(row_count):
    line = input("Введите строку: ")
    for ch in line:
        all_chars.append(ch)

print(all_chars)