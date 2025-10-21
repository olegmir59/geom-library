"""
Юнит-тесты для класса Triangle используя unittest.
"""

import unittest
import math
from geom_library import Triangle, Shape


class TestTriangleClass(unittest.TestCase):
    """Тесты для класса Triangle."""
    
    def test_triangle_creation(self):
        """Тест создания треугольника."""
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.a, 3)
        self.assertEqual(triangle.b, 4)
        self.assertEqual(triangle.c, 5)
        self.assertEqual(triangle.sides, (3, 4, 5))
    
    def test_triangle_area_right(self):
        """Тест площади прямоугольного треугольника."""
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.area(), 6.0)
    
    def test_triangle_area_equilateral(self):
        """Тест площади равностороннего треугольника."""
        triangle = Triangle(5, 5, 5)
        expected = (5 ** 2 * math.sqrt(3)) / 4
        self.assertAlmostEqual(triangle.area(), expected, places=9)
    
    def test_triangle_area_isosceles(self):
        """Тест площади равнобедренного треугольника."""
        triangle = Triangle(5, 5, 6)
        s = (5 + 5 + 6) / 2
        expected = math.sqrt(s * (s - 5) * (s - 5) * (s - 6))
        self.assertAlmostEqual(triangle.area(), expected, places=9)
    
    def test_triangle_perimeter(self):
        """Тест вычисления периметра."""
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.perimeter(), 12)
    
    def test_triangle_is_right_angled_true(self):
        """Тест проверки прямоугольного треугольника (3-4-5)."""
        triangle = Triangle(3, 4, 5)
        self.assertTrue(triangle.is_right_angled())
    
    def test_triangle_is_right_angled_true_5_12_13(self):
        """Тест проверки прямоугольного треугольника (5-12-13)."""
        triangle = Triangle(5, 12, 13)
        self.assertTrue(triangle.is_right_angled())
    
    def test_triangle_is_right_angled_true_any_order(self):
        """Тест что порядок сторон не важен для определения прямоугольности."""
        self.assertTrue(Triangle(3, 4, 5).is_right_angled())
        self.assertTrue(Triangle(4, 3, 5).is_right_angled())
        self.assertTrue(Triangle(5, 3, 4).is_right_angled())
        self.assertTrue(Triangle(5, 4, 3).is_right_angled())
    
    def test_triangle_is_right_angled_false_equilateral(self):
        """Тест что равносторонний треугольник не прямоугольный."""
        triangle = Triangle(5, 5, 5)
        self.assertFalse(triangle.is_right_angled())
    
    def test_triangle_is_right_angled_false_general(self):
        """Тест что произвольный треугольник не прямоугольный."""
        triangle = Triangle(5, 6, 7)
        self.assertFalse(triangle.is_right_angled())
    
    def test_triangle_is_equilateral_true(self):
        """Тест проверки равностороннего треугольника."""
        triangle = Triangle(5, 5, 5)
        self.assertTrue(triangle.is_equilateral())
    
    def test_triangle_is_equilateral_false(self):
        """Тест что не равносторонний."""
        triangle = Triangle(3, 4, 5)
        self.assertFalse(triangle.is_equilateral())
    
    def test_triangle_is_isosceles_true(self):
        """Тест проверки равнобедренного треугольника."""
        self.assertTrue(Triangle(5, 5, 6).is_isosceles())
        self.assertTrue(Triangle(5, 6, 5).is_isosceles())
        self.assertTrue(Triangle(6, 5, 5).is_isosceles())
    
    def test_triangle_is_isosceles_true_equilateral(self):
        """Тест что равносторонний также равнобедренный."""
        triangle = Triangle(5, 5, 5)
        self.assertTrue(triangle.is_isosceles())
    
    def test_triangle_is_isosceles_false(self):
        """Тест что треугольник не равнобедренный."""
        triangle = Triangle(3, 4, 5)
        self.assertFalse(triangle.is_isosceles())
    
    def test_triangle_invalid_sides_sum_equal(self):
        """Тест с невалидными сторонами (сумма равна)."""
        with self.assertRaises(ValueError) as context:
            Triangle(1, 2, 3)
        self.assertIn("Стороны не образуют валидный треугольник", str(context.exception))
    
    def test_triangle_invalid_sides_sum_greater(self):
        """Тест с невалидными сторонами (сторона больше суммы)."""
        with self.assertRaises(ValueError) as context:
            Triangle(1, 2, 10)
        self.assertIn("Стороны не образуют валидный треугольник", str(context.exception))
    
    def test_triangle_negative_side(self):
        """Тест с отрицательной стороной."""
        with self.assertRaises(ValueError) as context:
            Triangle(-3, 4, 5)
        self.assertIn("должна быть положительным числом", str(context.exception))
    
    def test_triangle_zero_side(self):
        """Тест с нулевой стороной."""
        with self.assertRaises(ValueError) as context:
            Triangle(0, 4, 5)
        self.assertIn("должна быть положительным числом", str(context.exception))
    
    def test_triangle_invalid_type(self):
        """Тест с невалидным типом."""
        with self.assertRaises(TypeError) as context:
            Triangle("3", 4, 5)
        self.assertIn("должна быть числом", str(context.exception))
    
    def test_triangle_repr(self):
        """Тест строкового представления."""
        triangle = Triangle(3, 4, 5)
        self.assertEqual(repr(triangle), "Triangle(a=3, b=4, c=5)")
        self.assertEqual(str(triangle), "Triangle(a=3, b=4, c=5)")
    
    def test_triangle_equality(self):
        """Тест сравнения треугольников."""
        triangle1 = Triangle(3, 4, 5)
        triangle2 = Triangle(4, 5, 3)  # Порядок не важен
        triangle3 = Triangle(5, 12, 13)
        
        self.assertEqual(triangle1, triangle2)
        self.assertNotEqual(triangle1, triangle3)
    
    def test_triangle_is_shape(self):
        """Тест что Triangle является Shape."""
        triangle = Triangle(3, 4, 5)
        self.assertIsInstance(triangle, Shape)


if __name__ == '__main__':
    unittest.main()

