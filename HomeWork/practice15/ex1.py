import random

BASE_HP = 100
TRAP_HIT = 10
FOE_HIT = 50

TILE_POOL = "01010010101лмз"
dungeon = [random.choice(TILE_POOL) for _ in range(25)]

start_pos = random.randint(0, 24)
exit_pos = random.randint(0, 24)
while exit_pos == start_pos:
    exit_pos = random.randint(0, 24)

dungeon[start_pos] = "н"
dungeon[exit_pos] = "ф"

TILE_ICONS = {
    "0": "⬜",
    "1": "⬛",
    "л": "🔷",
    "м": "🟡",
    "ф": "🟫",
    "з": "😡",
    "н": "⭐",
}

rendered_tiles = []
for cell in dungeon:
    match cell:
        case "0":
            rendered_tiles.append(TILE_ICONS["0"])
        case "1":
            rendered_tiles.append(TILE_ICONS["1"])
        case "л":
            rendered_tiles.append(TILE_ICONS["л"])
        case "м":
            rendered_tiles.append(TILE_ICONS["м"])
        case "ф":
            rendered_tiles.append(TILE_ICONS["ф"])
        case "з":
            rendered_tiles.append(TILE_ICONS["з"])
        case "н":
            rendered_tiles.append(TILE_ICONS["н"])

print("Карта подземелья (5x5):")
for row_start in range(0, 25, 5):
    print("".join(rendered_tiles[row_start:row_start + 5]))

print("=" * 24)

entry_row, entry_col = divmod(start_pos, 5)
finish_row, finish_col = divmod(exit_pos, 5)

print(f"Точка старта: ряд {entry_row}, колонка {entry_col}")
print(f"Точка выхода: ряд {finish_row}, колонка {finish_col}")

manhattan_steps = abs(entry_row - finish_row) + abs(entry_col - finish_col)
print(f"Дистанция по клеткам: {manhattan_steps}")

coins_found = dungeon.count("м")
print(f"Добыто монет: {coins_found} × 🟡")

print("=" * 24)

traps_hit = dungeon.count("л")
foes_hit = dungeon.count("з")
total_damage = traps_hit * TRAP_HIT + foes_hit * FOE_HIT
remaining_hp = max(0, BASE_HP - total_damage)

print(f"Ловушек: {traps_hit} | Противников: {foes_hit}")
print(f"Запас жизни после забега: {remaining_hp} HP")

filled_hearts = remaining_hp // 10
empty_hearts = (BASE_HP - remaining_hp) // 10
hp_bar = "♥" * filled_hearts + "♡" * empty_hearts
print(f"Шкала HP: {hp_bar}")

verdict = "Персонаж пал в бою." if remaining_hp == 0 else "Забег завершён, герой жив."
print(f"Статус: {verdict}")
