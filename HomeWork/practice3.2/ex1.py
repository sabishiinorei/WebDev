scores = [1, 2, 3]
print("Исходный список:", scores)

scores[0] = 100
print("Список после замены элемента:", scores)
# list - изменяемый тип, поэтому присваивание по индексу работает.

coords = (1, 2, 3)
print("Исходный кортеж:", coords)
# Следующая строка вызовет TypeError: 'tuple' object does not support item assignment
# coords[0] = 100

word = "cat"
print("Исходная строка:", word)
# Следующая строка вызовет TypeError: 'str' object does not support item assignment
# word[0] = "b"
