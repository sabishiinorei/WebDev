print("Введите имена участников (каждое с новой строки).")
print("Когда закончите, введите 'Стоп'.")

between_count = 0
seen_alexandra = False

while True:
    participant = input().strip()

    if participant in ("Стоп", "Левон"):
        break

    if participant == "Александра":
        seen_alexandra = True
        continue

    if seen_alexandra:
        between_count += 1

print(between_count)