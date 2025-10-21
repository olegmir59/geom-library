"""
Примеры использования объектно-ориентированного API geom_library.

Демонстрирует:
- Создание объектов фигур
- Полиморфное вычисление площади
- Проверку на прямоугольность треугольника
- Легкость расширения новыми фигурами
"""

from geom_library import Circle, Triangle, Shape, calculate_area
import math


def print_shape_info(shape: Shape) -> None:
    """
    Выводит информацию о фигуре без знания её типа (полиморфизм).
    
    Args:
        shape: Любая фигура, наследующая Shape
    """
    print(f"   Фигура: {shape}")
    print(f"   Площадь: {shape.area():.2f}")
    
    # Дополнительная информация для конкретных типов
    if isinstance(shape, Circle):
        print(f"   Длина окружности: {shape.circumference():.2f}")
        print(f"   Диаметр: {shape.diameter():.2f}")
    elif isinstance(shape, Triangle):
        print(f"   Периметр: {shape.perimeter():.2f}")
        print(f"   Прямоугольный: {'Да' if shape.is_right_angled() else 'Нет'}")
        print(f"   Равносторонний: {'Да' if shape.is_equilateral() else 'Нет'}")
        print(f"   Равнобедренный: {'Да' if shape.is_isosceles() else 'Нет'}")


def main():
    print("=" * 70)
    print("Объектно-ориентированный API библиотеки geom_library")
    print("=" * 70)
    
    # 1. Создание фигур
    print("\n1. Создание объектов фигур:")
    print("-" * 70)
    
    circle1 = Circle(5)
    circle2 = Circle(10.5)
    triangle1 = Triangle(3, 4, 5)
    triangle2 = Triangle(5, 5, 5)
    triangle3 = Triangle(5, 12, 13)
    
    print(f"   {circle1}")
    print(f"   {circle2}")
    print(f"   {triangle1}")
    print(f"   {triangle2}")
    print(f"   {triangle3}")
    
    # 2. Полиморфное вычисление площади
    print("\n\n2. Полиморфное вычисление площади:")
    print("-" * 70)
    print("   (работаем с разными фигурами через единый интерфейс)")
    
    shapes = [circle1, triangle1, circle2, triangle2, triangle3]
    
    total_area = 0
    for i, shape in enumerate(shapes, 1):
        area = calculate_area(shape)  # Не знаем тип фигуры!
        total_area += area
        print(f"   {i}. {shape}: площадь = {area:.2f}")
    
    print(f"\n   Общая площадь всех фигур: {total_area:.2f}")
    
    # 3. Проверка на прямоугольность треугольника
    print("\n\n3. Проверка треугольников на прямоугольность:")
    print("-" * 70)
    
    test_triangles = [
        Triangle(3, 4, 5),      # Прямоугольный (3-4-5)
        Triangle(5, 12, 13),    # Прямоугольный (5-12-13)
        Triangle(8, 15, 17),    # Прямоугольный (8-15-17)
        Triangle(5, 5, 5),      # Равносторонний
        Triangle(5, 6, 7),      # Произвольный
        Triangle(5, 5, 8),      # Равнобедренный
    ]
    
    for triangle in test_triangles:
        is_right = triangle.is_right_angled()
        status = "[!] Прямоугольный" if is_right else "[ ] Не прямоугольный"
        print(f"   {status}: {triangle}")
    
    # 4. Детальная информация о фигурах
    print("\n\n4. Подробная информация о каждой фигуре:")
    print("-" * 70)
    
    print("\n   Круг 1:")
    print_shape_info(Circle(7))
    
    print("\n   Круг 2:")
    print_shape_info(Circle(12.5))
    
    print("\n   Прямоугольный треугольник (3-4-5):")
    print_shape_info(Triangle(3, 4, 5))
    
    print("\n   Равносторонний треугольник:")
    print_shape_info(Triangle(6, 6, 6))
    
    print("\n   Равнобедренный треугольник:")
    print_shape_info(Triangle(5, 5, 8))
    
    # 5. Демонстрация расширяемости
    print("\n\n5. Легкость добавления новых фигур:")
    print("-" * 70)
    print("""
   Чтобы добавить новую фигуру, достаточно:
   
   1. Создать класс, наследующий Shape
   2. Реализовать метод area()
   3. Реализовать метод __repr__()
   
   Пример:
   
   class Rectangle(Shape):
       def __init__(self, width, height):
           self.width = width
           self.height = height
       
       def area(self):
           return self.width * self.height
       
       def __repr__(self):
           return f"Rectangle(width={self.width}, height={self.height})"
   
   И всё! Новая фигура будет работать со всеми существующими функциями,
   включая calculate_area() и любыми другими функциями, принимающими Shape.
    """)
    
    # 6. Сравнение с функциональным API
    print("\n\n6. Сравнение API:")
    print("-" * 70)
    
    print("\n   Старый функциональный API (всё ещё работает):")
    print("   " + "-" * 66)
    from geom_library import circle_area, triangle_area
    
    print(f"   circle_area(5) = {circle_area(5):.2f}")
    print(f"   triangle_area(3, 4, 5) = {triangle_area(3, 4, 5):.2f}")
    
    print("\n   Новый объектно-ориентированный API (рекомендуется):")
    print("   " + "-" * 66)
    
    circle = Circle(5)
    triangle = Triangle(3, 4, 5)
    
    print(f"   circle = Circle(5)")
    print(f"   circle.area() = {circle.area():.2f}")
    print(f"   circle.circumference() = {circle.circumference():.2f}")
    print()
    print(f"   triangle = Triangle(3, 4, 5)")
    print(f"   triangle.area() = {triangle.area():.2f}")
    print(f"   triangle.is_right_angled() = {triangle.is_right_angled()}")
    print(f"   triangle.perimeter() = {triangle.perimeter():.2f}")
    
    # 7. Практический пример
    print("\n\n7. Практический пример: вычисление материалов для ремонта:")
    print("-" * 70)
    
    # Комната состоит из разных поверхностей
    surfaces = [
        ("Пол (прямоугольник)", Circle(3)),  # Круглый пол радиусом 3м
        ("Стена 1", Triangle(4, 3, 5)),       # Треугольная стена
        ("Окно", Circle(0.5)),                # Круглое окно радиусом 0.5м
    ]
    
    total_surface = sum(calculate_area(surface) for _, surface in surfaces)
    
    print("\n   Поверхности для покраски:")
    for name, surface in surfaces:
        print(f"   - {name}: {calculate_area(surface):.2f} кв.м")
    
    print(f"\n   Общая площадь: {total_surface:.2f} кв.м")
    print(f"   Требуется краски (1 литр на 5 кв.м): {total_surface / 5:.2f} литров")
    
    print("\n" + "=" * 70)
    print("Все примеры выполнены успешно!")
    print("=" * 70)


if __name__ == "__main__":
    main()

