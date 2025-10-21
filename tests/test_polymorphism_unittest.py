"""
Юнит-тесты для полиморфизма используя unittest.
"""

import unittest
import math
from geom_library import Circle, Triangle, Shape, calculate_area


class TestPolymorphism(unittest.TestCase):
    """Тесты для полиморфного поведения."""
    
    def test_calculate_area_with_circle(self):
        """Тест calculate_area с кругом."""
        circle = Circle(5)
        area = calculate_area(circle)
        self.assertEqual(area, math.pi * 25)
    
    def test_calculate_area_with_triangle(self):
        """Тест calculate_area с треугольником."""
        triangle = Triangle(3, 4, 5)
        area = calculate_area(triangle)
        self.assertEqual(area, 6.0)
    
    def test_calculate_area_with_list_of_shapes(self):
        """Тест вычисления площади для списка разных фигур."""
        shapes = [
            Circle(5),
            Triangle(3, 4, 5),
            Circle(10),
            Triangle(5, 5, 5)
        ]
        
        areas = [calculate_area(shape) for shape in shapes]
        
        self.assertEqual(len(areas), 4)
        self.assertEqual(areas[0], math.pi * 25)
        self.assertEqual(areas[1], 6.0)
        self.assertEqual(areas[2], math.pi * 100)
        self.assertAlmostEqual(areas[3], (5 ** 2 * math.sqrt(3)) / 4, places=9)
    
    def test_all_shapes_have_area_method(self):
        """Тест что все фигуры имеют метод area()."""
        circle = Circle(5)
        triangle = Triangle(3, 4, 5)
        
        self.assertTrue(hasattr(circle, 'area'))
        self.assertTrue(callable(circle.area))
        self.assertTrue(hasattr(triangle, 'area'))
        self.assertTrue(callable(triangle.area))
    
    def test_shape_interface(self):
        """Тест что все фигуры реализуют интерфейс Shape."""
        shapes = [Circle(5), Triangle(3, 4, 5)]
        
        for shape in shapes:
            self.assertIsInstance(shape, Shape)
            # Проверяем что можно вызвать area() без знания типа
            area = shape.area()
            self.assertIsInstance(area, (int, float))
            self.assertGreater(area, 0)


class TestBackwardCompatibility(unittest.TestCase):
    """Тесты обратной совместимости - старые функции должны работать."""
    
    def test_circle_area_function_still_works(self):
        """Тест что старая функция circle_area работает."""
        from geom_library import circle_area
        
        area = circle_area(5)
        self.assertEqual(area, math.pi * 25)
    
    def test_triangle_area_function_still_works(self):
        """Тест что старая функция triangle_area работает."""
        from geom_library import triangle_area
        
        area = triangle_area(3, 4, 5)
        self.assertEqual(area, 6.0)
    
    def test_functions_raise_same_errors(self):
        """Тест что функции выбрасывают те же ошибки."""
        from geom_library import circle_area, triangle_area
        
        with self.assertRaises(ValueError):
            circle_area(-5)
        
        with self.assertRaises(TypeError):
            circle_area("5")
        
        with self.assertRaises(ValueError):
            triangle_area(1, 2, 10)


if __name__ == '__main__':
    unittest.main()

