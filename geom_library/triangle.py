"""
Класс для работы с треугольником.
"""

import math
from typing import Union, Tuple
from .base import Shape


class Triangle(Shape):
    """
    Класс, представляющий треугольник.
    
    Attributes:
        a, b, c: Стороны треугольника
    """
    
    def __init__(
        self, 
        side_a: Union[int, float], 
        side_b: Union[int, float], 
        side_c: Union[int, float]
    ):
        """
        Создает треугольник с заданными сторонами.
        
        Args:
            side_a: Длина первой стороны (должна быть положительным числом)
            side_b: Длина второй стороны (должна быть положительным числом)
            side_c: Длина третьей стороны (должна быть положительным числом)
            
        Raises:
            ValueError: Если стороны не образуют валидный треугольник
            TypeError: Если хотя бы одна из сторон не является числом
            
        Examples:
            >>> triangle = Triangle(3, 4, 5)
            >>> triangle.area()
            6.0
            >>> triangle.is_right_angled()
            True
        """
        sides = [side_a, side_b, side_c]
        
        # Проверка типов
        for i, side in enumerate(sides, 1):
            if not isinstance(side, (int, float)):
                raise TypeError(
                    f"Сторона {i} должна быть числом, получено: {type(side).__name__}"
                )
        
        # Проверка что все стороны положительные
        for i, side in enumerate(sides, 1):
            if side <= 0:
                raise ValueError(
                    f"Сторона {i} должна быть положительным числом, получено: {side}"
                )
        
        # Проверка неравенства треугольника
        if side_a >= side_b + side_c:
            raise ValueError(
                f"Стороны не образуют валидный треугольник: "
                f"сторона a ({side_a}) >= b + c ({side_b + side_c})"
            )
        if side_b >= side_a + side_c:
            raise ValueError(
                f"Стороны не образуют валидный треугольник: "
                f"сторона b ({side_b}) >= a + c ({side_a + side_c})"
            )
        if side_c >= side_a + side_b:
            raise ValueError(
                f"Стороны не образуют валидный треугольник: "
                f"сторона c ({side_c}) >= a + b ({side_a + side_b})"
            )
        
        self._side_a = side_a
        self._side_b = side_b
        self._side_c = side_c
    
    @property
    def sides(self) -> Tuple[float, float, float]:
        """Возвращает кортеж из трех сторон треугольника."""
        return (self._side_a, self._side_b, self._side_c)
    
    @property
    def a(self) -> float:
        """Возвращает длину стороны a."""
        return self._side_a
    
    @property
    def b(self) -> float:
        """Возвращает длину стороны b."""
        return self._side_b
    
    @property
    def c(self) -> float:
        """Возвращает длину стороны c."""
        return self._side_c
    
    def area(self) -> float:
        """
        Вычисляет площадь треугольника по формуле Герона.
        
        Формула Герона: S = √[p × (p - a) × (p - b) × (p - c)],
        где p = (a + b + c) / 2 - полупериметр треугольника.
        
        Returns:
            Площадь треугольника
        """
        semi_perimeter = (self._side_a + self._side_b + self._side_c) / 2
        area = math.sqrt(
            semi_perimeter * 
            (semi_perimeter - self._side_a) * 
            (semi_perimeter - self._side_b) * 
            (semi_perimeter - self._side_c)
        )
        return area
    
    def perimeter(self) -> float:
        """
        Вычисляет периметр треугольника.
        
        Returns:
            Периметр треугольника (a + b + c)
        """
        return self._side_a + self._side_b + self._side_c
    
    def is_right_angled(self, tolerance: float = 1e-9) -> bool:
        """
        Проверяет, является ли треугольник прямоугольным.
        
        Треугольник является прямоугольным, если выполняется теорема Пифагора:
        квадрат гипотенузы равен сумме квадратов катетов (a² + b² = c²).
        
        Args:
            tolerance: Допустимая погрешность для сравнения с плавающей точкой
            
        Returns:
            True, если треугольник прямоугольный, иначе False
            
        Examples:
            >>> Triangle(3, 4, 5).is_right_angled()
            True
            >>> Triangle(5, 5, 5).is_right_angled()
            False
            >>> Triangle(5, 12, 13).is_right_angled()
            True
        """
        sides = sorted([self._side_a, self._side_b, self._side_c])
        # Проверяем теорему Пифагора: a² + b² = c²
        # где c - наибольшая сторона (гипотенуза)
        sum_of_squares = sides[0] ** 2 + sides[1] ** 2
        hypotenuse_squared = sides[2] ** 2
        
        return abs(sum_of_squares - hypotenuse_squared) < tolerance
    
    def is_equilateral(self, tolerance: float = 1e-9) -> bool:
        """
        Проверяет, является ли треугольник равносторонним.
        
        Args:
            tolerance: Допустимая погрешность для сравнения с плавающей точкой
            
        Returns:
            True, если треугольник равносторонний, иначе False
        """
        return (
            abs(self._side_a - self._side_b) < tolerance and
            abs(self._side_b - self._side_c) < tolerance
        )
    
    def is_isosceles(self, tolerance: float = 1e-9) -> bool:
        """
        Проверяет, является ли треугольник равнобедренным.
        
        Args:
            tolerance: Допустимая погрешность для сравнения с плавающей точкой
            
        Returns:
            True, если треугольник равнобедренный, иначе False
        """
        return (
            abs(self._side_a - self._side_b) < tolerance or
            abs(self._side_b - self._side_c) < tolerance or
            abs(self._side_a - self._side_c) < tolerance
        )
    
    def __repr__(self) -> str:
        """Строковое представление треугольника."""
        return f"Triangle(a={self._side_a}, b={self._side_b}, c={self._side_c})"
    
    def __eq__(self, other) -> bool:
        """Сравнение двух треугольников."""
        if not isinstance(other, Triangle):
            return False
        # Треугольники равны, если их стороны равны (в любом порядке)
        self_sides = sorted([self._side_a, self._side_b, self._side_c])
        other_sides = sorted([other._side_a, other._side_b, other._side_c])
        return self_sides == other_sides

