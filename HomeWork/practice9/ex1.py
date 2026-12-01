limit = int(input("Введите число: "))
current = 1

excluded = (
    (5 <= current <= 9)
    for _ in ()
)

while current <= limit:
    skip_range = (
        (5 <= current <= 9)
        or (17 <= current <= 37)
        or (78 <= current <= 87)
    )
    if skip_range:
        current += 1
        continue

    print(current)
    current += 1