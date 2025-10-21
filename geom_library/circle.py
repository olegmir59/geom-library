"""
Класс для работы с кругом.
"""

import math
from typing import Union
from .base import Shape


class Circle(Shape):
    """
    Класс, представляющий круг.
    
    Attributes:
        radius: Радиус круга
    """
    
    def __init__(self, radius: Union[int, float]):
        """
        Создает круг с заданным радиусом.
        
        Args:
            radius: Радиус круга (должен быть положительным числом)
            
        Raises:
            ValueError: Если радиус отрицательный или равен нулю
            TypeError: Если радиус не является числом
            
        Examples:
            >>> circle = Circle(5)
            >>> circle.area()
            78.53981633974483
        """
        if not isinstance(radius, (int, float)):
            raise TypeError(
                f"Радиус должен быть числом, получено: {type(radius).__name__}"
            )
        
        if radius <= 0:
            raise ValueError(
                f"Радиус должен быть положительным числом, получено: {radius}"
            )
        
        self._radius = radius
    
    @property
    def radius(self) -> float:
        """Возвращает радиус круга."""
        return self._radius
    
    def area(self) -> float:
        """
        Вычисляет площадь круга.
        
        Returns:
            Площадь круга (π × r²)
        """
        return math.pi * self._radius ** 2
    
    def circumference(self) -> float:
        """
        Вычисляет длину окружности.
        
        Returns:
            Длина окружности (2 × π × r)
        """
        return 2 * math.pi * self._radius
    
    def diameter(self) -> float:
        """
        Вычисляет диаметр круга.
        
        Returns:
            Диаметр круга (2 × r)
        """
        return 2 * self._radius
    
    def __repr__(self) -> str:
        """Строковое представление круга."""
        return f"Circle(radius={self._radius})"
    
    def __eq__(self, other) -> bool:
        """Сравнение двух кругов."""
        if not isinstance(other, Circle):
            return False
        return self._radius == other._radius

