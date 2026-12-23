first_val = int(input("Введите первое число: "))

while True:
    second_val = int(input("Введите второе число: "))
    if second_val > first_val:
        break
    print("Введите второе число снова.")

while True:
    third_val = int(input("Введите третье число: "))
    if third_val > second_val:
        print("Последовательность принята")
        break
    print("Введите третье число снова.")
