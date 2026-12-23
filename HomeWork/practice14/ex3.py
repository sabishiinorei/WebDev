import random

rows_count = random.randint(2, 5)
source_table = [
    [random.randint(-10, 10) for _ in range(random.randint(2, 5))]
    for _ in range(rows_count)
]

print("Стартовая таблица:", source_table)

positive_table = [
    [cell for cell in row if cell > 0]
    for row in source_table
]

print("Только положительные значения:", positive_table)
