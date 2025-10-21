"""
Примеры использования geom_library.
"""

from geom_library import circle_area, triangle_area


def main():
    print("=" * 60)
    print("Примеры использования библиотеки geom_library")
    print("=" * 60)
    
    # Примеры вычисления площади круга
    print("\n1. Вычисление площади круга:")
    print("-" * 60)
    
    radius = 5
    area = circle_area(radius)
    print(f"   Радиус: {radius}")
    print(f"   Площадь: {area:.2f}")
    
    radius = 10.5
    area = circle_area(radius)
    print(f"\n   Радиус: {radius}")
    print(f"   Площадь: {area:.2f}")
    
    # Примеры вычисления площади треугольника
    print("\n\n2. Вычисление площади треугольника:")
    print("-" * 60)
    
    # Прямоугольный треугольник
    a, b, c = 3, 4, 5
    area = triangle_area(a, b, c)
    print(f"   Прямоугольный треугольник: {a}, {b}, {c}")
    print(f"   Площадь: {area:.2f}")
    
    # Равносторонний треугольник
    a = b = c = 6
    area = triangle_area(a, b, c)
    print(f"\n   Равносторонний треугольник: {a}, {b}, {c}")
    print(f"   Площадь: {area:.2f}")
    
    # Произвольный треугольник
    a, b, c = 7, 8, 9
    area = triangle_area(a, b, c)
    print(f"\n   Произвольный треугольник: {a}, {b}, {c}")
    print(f"   Площадь: {area:.2f}")
    
    # Примеры обработки ошибок
    print("\n\n3. Примеры обработки ошибок:")
    print("-" * 60)
    
    # Отрицательный радиус
    print("   Попытка создать круг с отрицательным радиусом:")
    try:
        circle_area(-5)
    except ValueError as e:
        print(f"   [!] Ошибка: {e}")
    
    # Невалидный тип
    print("\n   Попытка передать строку вместо числа:")
    try:
        circle_area("10")
    except TypeError as e:
        print(f"   [!] Ошибка: {e}")
    
    # Невалидный треугольник
    print("\n   Попытка создать треугольник с невалидными сторонами:")
    try:
        triangle_area(1, 2, 10)
    except ValueError as e:
        print(f"   [!] Ошибка: {e}")
    
    # Треугольник с отрицательной стороной
    print("\n   Попытка создать треугольник с отрицательной стороной:")
    try:
        triangle_area(-3, 4, 5)
    except ValueError as e:
        print(f"   [!] Ошибка: {e}")
    
    print("\n" + "=" * 60)
    print("Все примеры выполнены успешно!")
    print("=" * 60)


if __name__ == "__main__":
    main()

