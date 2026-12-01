weight, height = map(float, input("Введите ваш вес и рост через пробел: ").split())
bmi = weight / (height ** 2)

print(f"Ваш ИМТ: {bmi:,.1f}")