"""
Базовые классы для геометрических фигур.
"""

from abc import ABC, abstractmethod
from typing import Union


class Shape(ABC):
    """
    Абстрактный базовый класс для всех геометрических фигур.
    
    Все фигуры должны реализовывать метод area() для вычисления площади.
    Это позволяет работать с фигурами полиморфно, без знания их конкретного типа.
    """
    
    @abstractmethod
    def area(self) -> float:
        """
        Вычисляет площадь фигуры.
        
        Returns:
            Площадь фигуры
        """
        pass
    
    @abstractmethod
    def __repr__(self) -> str:
        """Строковое представление фигуры."""
        pass
    
    def __str__(self) -> str:
        """Пользовательское строковое представление."""
        return self.__repr__()


def calculate_area(shape: Shape) -> float:
    """
    Вычисляет площадь любой фигуры без знания её типа в compile-time.
    
    Это демонстрирует полиморфизм - мы можем работать с любой фигурой
    через единый интерфейс Shape, не зная конкретного типа.
    
    Args:
        shape: Любая фигура, наследующая Shape
        
    Returns:
        Площадь фигуры
        
    Examples:
        >>> from geom_library import Circle, Triangle
        >>> shapes = [Circle(5), Triangle(3, 4, 5)]
        >>> for shape in shapes:
        ...     print(f"{shape}: {calculate_area(shape)}")
        Circle(radius=5): 78.53981633974483
        Triangle(a=3, b=4, c=5): 6.0
    """
    return shape.area()

