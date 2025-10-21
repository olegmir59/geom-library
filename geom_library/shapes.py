"""
Модуль для вычисления площади геометрических фигур.

DEPRECATED: Рекомендуется использовать классы Circle и Triangle вместо функций.
Функции сохранены для обратной совместимости.
"""

import math
from typing import Union

# Импортируем классы для использования в функциях
from .circle import Circle
from .triangle import Triangle


def circle_area(radius: Union[int, float]) -> float:
    """
    Вычисляет площадь круга по радиусу.
    
    DEPRECATED: Рекомендуется использовать класс Circle вместо этой функции.
    Функция сохранена для обратной совместимости.
    
    Args:
        radius: Радиус круга (должен быть положительным числом)
        
    Returns:
        Площадь круга
        
    Raises:
        ValueError: Если радиус отрицательный или равен нулю
        TypeError: Если радиус не является числом
        
    Examples:
        >>> circle_area(5)
        78.53981633974483
        >>> circle_area(10)
        314.1592653589793
        
        Рекомендуемый подход:
        >>> from geom_library import Circle
        >>> circle = Circle(5)
        >>> circle.area()
        78.53981633974483
    """
    # Используем класс Circle для реализации
    circle = Circle(radius)
    return circle.area()


def triangle_area(side_a: Union[int, float], 
                  side_b: Union[int, float], 
                  side_c: Union[int, float]) -> float:
    """
    Вычисляет площадь треугольника по трем сторонам, используя формулу Герона.
    
    DEPRECATED: Рекомендуется использовать класс Triangle вместо этой функции.
    Функция сохранена для обратной совместимости.
    
    Формула Герона: S = sqrt(p * (p - a) * (p - b) * (p - c)),
    где p = (a + b + c) / 2 - полупериметр треугольника.
    
    Args:
        side_a: Длина первой стороны (должна быть положительным числом)
        side_b: Длина второй стороны (должна быть положительным числом)
        side_c: Длина третьей стороны (должна быть положительным числом)
        
    Returns:
        Площадь треугольника
        
    Raises:
        ValueError: Если стороны не образуют валидный треугольник
        TypeError: Если хотя бы одна из сторон не является числом
        
    Examples:
        >>> triangle_area(3, 4, 5)
        6.0
        >>> triangle_area(5, 5, 5)
        10.825317547305483
        
        Рекомендуемый подход:
        >>> from geom_library import Triangle
        >>> triangle = Triangle(3, 4, 5)
        >>> triangle.area()
        6.0
        >>> triangle.is_right_angled()
        True
    """
    # Используем класс Triangle для реализации
    triangle = Triangle(side_a, side_b, side_c)
    return triangle.area()

