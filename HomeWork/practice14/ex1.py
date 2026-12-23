import random

row_count = random.randint(2, 5)
matrix = [
    [random.randint(1, 100) for _ in range(random.randint(2, 5))]
    for _ in range(row_count)
]

print("Сгенерированная таблица:")
for line in matrix:
    print(line)

best_value = matrix[0][0]
best_row = 0
best_col = 0

for row_idx, line in enumerate(matrix):
    for col_idx, value in enumerate(line):
        if value > best_value:
            best_value = value
            best_row = row_idx
            best_col = col_idx

print(f"Наибольшее значение: {best_value}")
print(f"Номер строки (с 0): {best_row}")
print(f"Позиция внутри строки (с 0): {best_col}")
