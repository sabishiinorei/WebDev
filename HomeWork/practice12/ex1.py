upper_bound = 10
odd_numbers = []

for num in range(1, upper_bound + 1):
    if num % 2 != 0:
        odd_numbers.append(num)

print("Нечётные числа:", odd_numbers)