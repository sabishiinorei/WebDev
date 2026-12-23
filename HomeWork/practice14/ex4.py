import random

row_total = random.randint(2, 5)
grid = [
    [random.randint(1, 10) for _ in range(random.randint(2, 5))]
    for _ in range(row_total)
]

target_value = random.randint(1, 10)

print("Сетка значений:", grid)
print(f"Запрошенный элемент: {target_value}")

has_matches = False
for row_idx, row in enumerate(grid):
    for col_idx, cell in enumerate(row):
        if cell == target_value:
            print(f"Совпадение: ряд {row_idx}, позиция {col_idx}")
            has_matches = True

if not has_matches:
    print("Совпадений в таблице нет.")
