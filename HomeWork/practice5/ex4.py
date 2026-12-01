import math


def rect_area(width, height):
    return width * height


def circle_area(radius):
    return math.pi * (radius ** 2)


print("Прямоугольник:")
rect_w = float(input("Ширина: "))
rect_h = float(input("Высота: "))
print(f"Площадь: {rect_area(rect_w, rect_h):.2f}")

print("Круг:")
circle_r = float(input("Радиус: "))
print(f"Площадь: {circle_area(circle_r):.2f}")