"""
Пример расширения библиотеки новыми фигурами.

Демонстрирует легкость добавления новых геометрических фигур
без изменения существующего кода библиотеки.
"""

from geom_library import Shape, calculate_area, Circle, Triangle
from typing import Union
import math


# Пример 1: Прямоугольник
class Rectangle(Shape):
    """Класс прямоугольника."""
    
    def __init__(self, width: Union[int, float], height: Union[int, float]):
        """
        Создает прямоугольник.
        
        Args:
            width: Ширина прямоугольника
            height: Высота прямоугольника
        """
        if not isinstance(width, (int, float)) or not isinstance(height, (int, float)):
            raise TypeError("Ширина и высота должны быть числами")
        
        if width <= 0 or height <= 0:
            raise ValueError("Ширина и высота должны быть положительными")
        
        self._width = width
        self._height = height
    
    @property
    def width(self) -> float:
        return self._width
    
    @property
    def height(self) -> float:
        return self._height
    
    def area(self) -> float:
        """Вычисляет площадь прямоугольника."""
        return self._width * self._height
    
    def perimeter(self) -> float:
        """Вычисляет периметр прямоугольника."""
        return 2 * (self._width + self._height)
    
    def is_square(self) -> bool:
        """Проверяет, является ли прямоугольник квадратом."""
        return abs(self._width - self._height) < 1e-9
    
    def __repr__(self) -> str:
        return f"Rectangle(width={self._width}, height={self._height})"


# Пример 2: Эллипс
class Ellipse(Shape):
    """Класс эллипса."""
    
    def __init__(self, semi_major: Union[int, float], semi_minor: Union[int, float]):
        """
        Создает эллипс.
        
        Args:
            semi_major: Большая полуось
            semi_minor: Малая полуось
        """
        if not isinstance(semi_major, (int, float)) or not isinstance(semi_minor, (int, float)):
            raise TypeError("Полуоси должны быть числами")
        
        if semi_major <= 0 or semi_minor <= 0:
            raise ValueError("Полуоси должны быть положительными")
        
        self._semi_major = semi_major
        self._semi_minor = semi_minor
    
    @property
    def semi_major(self) -> float:
        return self._semi_major
    
    @property
    def semi_minor(self) -> float:
        return self._semi_minor
    
    def area(self) -> float:
        """Вычисляет площадь эллипса."""
        return math.pi * self._semi_major * self._semi_minor
    
    def is_circle(self) -> bool:
        """Проверяет, является ли эллипс кругом."""
        return abs(self._semi_major - self._semi_minor) < 1e-9
    
    def __repr__(self) -> str:
        return f"Ellipse(semi_major={self._semi_major}, semi_minor={self._semi_minor})"


# Пример 3: Трапеция
class Trapezoid(Shape):
    """Класс трапеции."""
    
    def __init__(
        self,
        base1: Union[int, float],
        base2: Union[int, float],
        height: Union[int, float]
    ):
        """
        Создает трапецию.
        
        Args:
            base1: Длина первого основания
            base2: Длина второго основания
            height: Высота трапеции
        """
        if not all(isinstance(x, (int, float)) for x in [base1, base2, height]):
            raise TypeError("Все параметры должны быть числами")
        
        if any(x <= 0 for x in [base1, base2, height]):
            raise ValueError("Все параметры должны быть положительными")
        
        self._base1 = base1
        self._base2 = base2
        self._height = height
    
    @property
    def base1(self) -> float:
        return self._base1
    
    @property
    def base2(self) -> float:
        return self._base2
    
    @property
    def height(self) -> float:
        return self._height
    
    def area(self) -> float:
        """Вычисляет площадь трапеции."""
        return (self._base1 + self._base2) * self._height / 2
    
    def __repr__(self) -> str:
        return f"Trapezoid(base1={self._base1}, base2={self._base2}, height={self._height})"


def main():
    print("=" * 70)
    print("Расширение библиотеки новыми фигурами")
    print("=" * 70)
    
    print("\n1. Создание новых фигур:")
    print("-" * 70)
    
    # Создаем различные фигуры
    shapes = [
        # Встроенные фигуры
        Circle(5),
        Triangle(3, 4, 5),
        
        # Новые фигуры
        Rectangle(4, 6),
        Rectangle(5, 5),  # Квадрат
        Ellipse(5, 3),
        Ellipse(4, 4),    # Круг
        Trapezoid(5, 3, 4),
    ]
    
    for shape in shapes:
        print(f"   {shape}")
    
    print("\n2. Полиморфное вычисление площади:")
    print("-" * 70)
    print("   (все фигуры работают с calculate_area одинаково!)\n")
    
    total_area = 0
    for shape in shapes:
        area = calculate_area(shape)
        total_area += area
        print(f"   {shape}")
        print(f"   Площадь: {area:.2f}\n")
    
    print(f"   Общая площадь всех фигур: {total_area:.2f}")
    
    print("\n3. Специфичные методы для каждой фигуры:")
    print("-" * 70)
    
    rect1 = Rectangle(4, 6)
    rect2 = Rectangle(5, 5)
    
    print(f"\n   {rect1}")
    print(f"   Площадь: {rect1.area():.2f}")
    print(f"   Периметр: {rect1.perimeter():.2f}")
    print(f"   Это квадрат? {'Да' if rect1.is_square() else 'Нет'}")
    
    print(f"\n   {rect2}")
    print(f"   Площадь: {rect2.area():.2f}")
    print(f"   Периметр: {rect2.perimeter():.2f}")
    print(f"   Это квадрат? {'Да' if rect2.is_square() else 'Нет'}")
    
    ellipse1 = Ellipse(5, 3)
    ellipse2 = Ellipse(4, 4)
    
    print(f"\n   {ellipse1}")
    print(f"   Площадь: {ellipse1.area():.2f}")
    print(f"   Это круг? {'Да' if ellipse1.is_circle() else 'Нет'}")
    
    print(f"\n   {ellipse2}")
    print(f"   Площадь: {ellipse2.area():.2f}")
    print(f"   Это круг? {'Да' if ellipse2.is_circle() else 'Нет'}")
    
    print("\n4. Работа со списками разнородных фигур:")
    print("-" * 70)
    
    # Смешанная коллекция фигур
    mixed_shapes = [
        Circle(3),
        Rectangle(5, 10),
        Triangle(6, 8, 10),
        Ellipse(4, 2),
        Trapezoid(6, 4, 5),
    ]
    
    print("\n   Статистика по фигурам:")
    print(f"   Всего фигур: {len(mixed_shapes)}")
    
    # Подсчет по типам
    type_counts = {}
    for shape in mixed_shapes:
        shape_type = type(shape).__name__
        type_counts[shape_type] = type_counts.get(shape_type, 0) + 1
    
    for shape_type, count in sorted(type_counts.items()):
        print(f"   - {shape_type}: {count}")
    
    # Минимальная и максимальная площадь
    areas = [shape.area() for shape in mixed_shapes]
    print(f"\n   Минимальная площадь: {min(areas):.2f}")
    print(f"   Максимальная площадь: {max(areas):.2f}")
    print(f"   Средняя площадь: {sum(areas) / len(areas):.2f}")
    
    print("\n5. Фильтрация фигур по критериям:")
    print("-" * 70)
    
    # Фигуры с площадью больше 30
    large_shapes = [s for s in mixed_shapes if s.area() > 30]
    print(f"\n   Фигуры с площадью > 30:")
    for shape in large_shapes:
        print(f"   - {shape}: {shape.area():.2f}")
    
    # Только круглые фигуры (Circle)
    circular_shapes = [s for s in mixed_shapes if isinstance(s, Circle)]
    print(f"\n   Только круги:")
    for shape in circular_shapes:
        print(f"   - {shape}: {shape.area():.2f}")
    
    # Только четырехугольники
    quadrilaterals = [s for s in mixed_shapes if isinstance(s, (Rectangle, Trapezoid))]
    print(f"\n   Только четырехугольники:")
    for shape in quadrilaterals:
        print(f"   - {shape}: {shape.area():.2f}")
    
    print("\n" + "=" * 70)
    print("Демонстрация завершена!")
    print("=" * 70)
    print("""
Ключевые преимущества объектно-ориентированного подхода:

1. Легкость расширения - добавление новой фигуры не требует изменения
   существующего кода

2. Полиморфизм - все фигуры работают через единый интерфейс Shape

3. Инкапсуляция - каждая фигура управляет своими данными и методами

4. Переиспользование кода - общие паттерны работы с фигурами

5. Типобезопасность - благодаря наследованию от Shape
    """)


if __name__ == "__main__":
    main()

