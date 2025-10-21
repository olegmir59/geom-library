"""
Geom Library - Библиотека для вычисления площади геометрических фигур.

Библиотека предоставляет два способа работы с фигурами:

1. Функциональный API (обратная совместимость):
   - circle_area(radius) - вычисление площади круга
   - triangle_area(a, b, c) - вычисление площади треугольника

2. Объектно-ориентированный API (рекомендуется):
   - Circle(radius) - класс круга
   - Triangle(a, b, c) - класс треугольника
   - calculate_area(shape) - полиморфное вычисление площади
   
Объектно-ориентированный подход позволяет:
- Легко добавлять новые фигуры
- Работать с фигурами полиморфно
- Использовать дополнительные методы (is_right_angled, perimeter и т.д.)
"""

# Импорт классов
from .base import Shape, calculate_area
from .circle import Circle
from .triangle import Triangle

# Импорт функций для обратной совместимости
from .shapes import circle_area, triangle_area

__version__ = "2.0.0"
__all__ = [
    # Классы
    "Shape",
    "Circle",
    "Triangle",
    # Функции
    "calculate_area",
    "circle_area",
    "triangle_area",
]

