"""
Юнит-тесты для класса Circle используя unittest.
"""

import unittest
import math
from geom_library import Circle, Shape


class TestCircleClass(unittest.TestCase):
    """Тесты для класса Circle."""
    
    def test_circle_creation(self):
        """Тест создания круга."""
        circle = Circle(5)
        self.assertEqual(circle.radius, 5)
    
    def test_circle_area(self):
        """Тест вычисления площади круга."""
        circle = Circle(5)
        expected = math.pi * 25
        self.assertEqual(circle.area(), expected)
    
    def test_circle_area_float_radius(self):
        """Тест с дробным радиусом."""
        circle = Circle(3.5)
        expected = math.pi * 3.5 ** 2
        self.assertEqual(circle.area(), expected)
    
    def test_circle_circumference(self):
        """Тест вычисления длины окружности."""
        circle = Circle(5)
        expected = 2 * math.pi * 5
        self.assertEqual(circle.circumference(), expected)
    
    def test_circle_diameter(self):
        """Тест вычисления диаметра."""
        circle = Circle(5)
        self.assertEqual(circle.diameter(), 10)
    
    def test_circle_negative_radius(self):
        """Тест с отрицательным радиусом."""
        with self.assertRaises(ValueError) as context:
            Circle(-5)
        self.assertIn("Радиус должен быть положительным числом", str(context.exception))
    
    def test_circle_zero_radius(self):
        """Тест с нулевым радиусом."""
        with self.assertRaises(ValueError) as context:
            Circle(0)
        self.assertIn("Радиус должен быть положительным числом", str(context.exception))
    
    def test_circle_invalid_type(self):
        """Тест с невалидным типом."""
        with self.assertRaises(TypeError) as context:
            Circle("5")
        self.assertIn("Радиус должен быть числом", str(context.exception))
    
    def test_circle_repr(self):
        """Тест строкового представления."""
        circle = Circle(5)
        self.assertEqual(repr(circle), "Circle(radius=5)")
        self.assertEqual(str(circle), "Circle(radius=5)")
    
    def test_circle_equality(self):
        """Тест сравнения кругов."""
        circle1 = Circle(5)
        circle2 = Circle(5)
        circle3 = Circle(10)
        
        self.assertEqual(circle1, circle2)
        self.assertNotEqual(circle1, circle3)
    
    def test_circle_is_shape(self):
        """Тест что Circle является Shape."""
        circle = Circle(5)
        self.assertIsInstance(circle, Shape)


if __name__ == '__main__':
    unittest.main()

