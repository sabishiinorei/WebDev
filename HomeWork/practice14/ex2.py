import random

rows_total = random.randint(2, 5)
grid = [
    [random.randint(1, 100) for _ in range(random.randint(2, 5))]
    for _ in range(rows_total)
]

print("Матрица с разной длиной строк:")
for line in grid:
    print(line)

grand_total = 0
top_sum = 0
top_row_idx = 0

for row_idx, line in enumerate(grid):
    current_row_sum = sum(line)
    print(f"Итог по строке №{row_idx}: {current_row_sum}")

    grand_total += current_row_sum
    if current_row_sum > top_sum:
        top_sum = current_row_sum
        top_row_idx = row_idx

print(f"Сумма всех элементов: {grand_total}")
print(f"Лидер — строка №{top_row_idx} (набрала {top_sum})")
