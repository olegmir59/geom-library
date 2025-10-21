"""
Юнит-тесты для классов Circle и Triangle.
"""

import math
import pytest
from geom_library import Circle, Triangle, Shape, calculate_area


class TestCircleClass:
    """Тесты для класса Circle."""
    
    def test_circle_creation(self):
        """Тест создания круга."""
        circle = Circle(5)
        assert circle.radius == 5
    
    def test_circle_area(self):
        """Тест вычисления площади круга."""
        circle = Circle(5)
        expected = math.pi * 25
        assert circle.area() == expected
    
    def test_circle_area_float_radius(self):
        """Тест с дробным радиусом."""
        circle = Circle(3.5)
        expected = math.pi * 3.5 ** 2
        assert circle.area() == expected
    
    def test_circle_circumference(self):
        """Тест вычисления длины окружности."""
        circle = Circle(5)
        expected = 2 * math.pi * 5
        assert circle.circumference() == expected
    
    def test_circle_diameter(self):
        """Тест вычисления диаметра."""
        circle = Circle(5)
        assert circle.diameter() == 10
    
    def test_circle_negative_radius(self):
        """Тест с отрицательным радиусом."""
        with pytest.raises(ValueError, match="Радиус должен быть положительным числом"):
            Circle(-5)
    
    def test_circle_zero_radius(self):
        """Тест с нулевым радиусом."""
        with pytest.raises(ValueError, match="Радиус должен быть положительным числом"):
            Circle(0)
    
    def test_circle_invalid_type(self):
        """Тест с невалидным типом."""
        with pytest.raises(TypeError, match="Радиус должен быть числом"):
            Circle("5")
    
    def test_circle_repr(self):
        """Тест строкового представления."""
        circle = Circle(5)
        assert repr(circle) == "Circle(radius=5)"
        assert str(circle) == "Circle(radius=5)"
    
    def test_circle_equality(self):
        """Тест сравнения кругов."""
        circle1 = Circle(5)
        circle2 = Circle(5)
        circle3 = Circle(10)
        
        assert circle1 == circle2
        assert circle1 != circle3
    
    def test_circle_is_shape(self):
        """Тест что Circle является Shape."""
        circle = Circle(5)
        assert isinstance(circle, Shape)


class TestTriangleClass:
    """Тесты для класса Triangle."""
    
    def test_triangle_creation(self):
        """Тест создания треугольника."""
        triangle = Triangle(3, 4, 5)
        assert triangle.a == 3
        assert triangle.b == 4
        assert triangle.c == 5
        assert triangle.sides == (3, 4, 5)
    
    def test_triangle_area_right(self):
        """Тест площади прямоугольного треугольника."""
        triangle = Triangle(3, 4, 5)
        assert triangle.area() == 6.0
    
    def test_triangle_area_equilateral(self):
        """Тест площади равностороннего треугольника."""
        triangle = Triangle(5, 5, 5)
        expected = (5 ** 2 * math.sqrt(3)) / 4
        assert math.isclose(triangle.area(), expected, rel_tol=1e-9)
    
    def test_triangle_area_isosceles(self):
        """Тест площади равнобедренного треугольника."""
        triangle = Triangle(5, 5, 6)
        s = (5 + 5 + 6) / 2
        expected = math.sqrt(s * (s - 5) * (s - 5) * (s - 6))
        assert math.isclose(triangle.area(), expected, rel_tol=1e-9)
    
    def test_triangle_perimeter(self):
        """Тест вычисления периметра."""
        triangle = Triangle(3, 4, 5)
        assert triangle.perimeter() == 12
    
    def test_triangle_is_right_angled_true(self):
        """Тест проверки прямоугольного треугольника (3-4-5)."""
        triangle = Triangle(3, 4, 5)
        assert triangle.is_right_angled() is True
    
    def test_triangle_is_right_angled_true_5_12_13(self):
        """Тест проверки прямоугольного треугольника (5-12-13)."""
        triangle = Triangle(5, 12, 13)
        assert triangle.is_right_angled() is True
    
    def test_triangle_is_right_angled_true_any_order(self):
        """Тест что порядок сторон не важен для определения прямоугольности."""
        assert Triangle(3, 4, 5).is_right_angled() is True
        assert Triangle(4, 3, 5).is_right_angled() is True
        assert Triangle(5, 3, 4).is_right_angled() is True
        assert Triangle(5, 4, 3).is_right_angled() is True
    
    def test_triangle_is_right_angled_false_equilateral(self):
        """Тест что равносторонний треугольник не прямоугольный."""
        triangle = Triangle(5, 5, 5)
        assert triangle.is_right_angled() is False
    
    def test_triangle_is_right_angled_false_general(self):
        """Тест что произвольный треугольник не прямоугольный."""
        triangle = Triangle(5, 6, 7)
        assert triangle.is_right_angled() is False
    
    def test_triangle_is_equilateral_true(self):
        """Тест проверки равностороннего треугольника."""
        triangle = Triangle(5, 5, 5)
        assert triangle.is_equilateral() is True
    
    def test_triangle_is_equilateral_false(self):
        """Тест что не равносторонний."""
        triangle = Triangle(3, 4, 5)
        assert triangle.is_equilateral() is False
    
    def test_triangle_is_isosceles_true(self):
        """Тест проверки равнобедренного треугольника."""
        assert Triangle(5, 5, 6).is_isosceles() is True
        assert Triangle(5, 6, 5).is_isosceles() is True
        assert Triangle(6, 5, 5).is_isosceles() is True
    
    def test_triangle_is_isosceles_true_equilateral(self):
        """Тест что равносторонний также равнобедренный."""
        triangle = Triangle(5, 5, 5)
        assert triangle.is_isosceles() is True
    
    def test_triangle_is_isosceles_false(self):
        """Тест что треугольник не равнобедренный."""
        triangle = Triangle(3, 4, 5)
        assert triangle.is_isosceles() is False
    
    def test_triangle_invalid_sides_sum_equal(self):
        """Тест с невалидными сторонами (сумма равна)."""
        with pytest.raises(ValueError, match="Стороны не образуют валидный треугольник"):
            Triangle(1, 2, 3)
    
    def test_triangle_invalid_sides_sum_greater(self):
        """Тест с невалидными сторонами (сторона больше суммы)."""
        with pytest.raises(ValueError, match="Стороны не образуют валидный треугольник"):
            Triangle(1, 2, 10)
    
    def test_triangle_negative_side(self):
        """Тест с отрицательной стороной."""
        with pytest.raises(ValueError, match="должна быть положительным числом"):
            Triangle(-3, 4, 5)
    
    def test_triangle_zero_side(self):
        """Тест с нулевой стороной."""
        with pytest.raises(ValueError, match="должна быть положительным числом"):
            Triangle(0, 4, 5)
    
    def test_triangle_invalid_type(self):
        """Тест с невалидным типом."""
        with pytest.raises(TypeError, match="должна быть числом"):
            Triangle("3", 4, 5)
    
    def test_triangle_repr(self):
        """Тест строкового представления."""
        triangle = Triangle(3, 4, 5)
        assert repr(triangle) == "Triangle(a=3, b=4, c=5)"
        assert str(triangle) == "Triangle(a=3, b=4, c=5)"
    
    def test_triangle_equality(self):
        """Тест сравнения треугольников."""
        triangle1 = Triangle(3, 4, 5)
        triangle2 = Triangle(4, 5, 3)  # Порядок не важен
        triangle3 = Triangle(5, 12, 13)
        
        assert triangle1 == triangle2
        assert triangle1 != triangle3
    
    def test_triangle_is_shape(self):
        """Тест что Triangle является Shape."""
        triangle = Triangle(3, 4, 5)
        assert isinstance(triangle, Shape)


class TestPolymorphism:
    """Тесты для полиморфного поведения."""
    
    def test_calculate_area_with_circle(self):
        """Тест calculate_area с кругом."""
        circle = Circle(5)
        area = calculate_area(circle)
        assert area == math.pi * 25
    
    def test_calculate_area_with_triangle(self):
        """Тест calculate_area с треугольником."""
        triangle = Triangle(3, 4, 5)
        area = calculate_area(triangle)
        assert area == 6.0
    
    def test_calculate_area_with_list_of_shapes(self):
        """Тест вычисления площади для списка разных фигур."""
        shapes = [
            Circle(5),
            Triangle(3, 4, 5),
            Circle(10),
            Triangle(5, 5, 5)
        ]
        
        areas = [calculate_area(shape) for shape in shapes]
        
        assert len(areas) == 4
        assert areas[0] == math.pi * 25
        assert areas[1] == 6.0
        assert areas[2] == math.pi * 100
        assert math.isclose(areas[3], (5 ** 2 * math.sqrt(3)) / 4, rel_tol=1e-9)
    
    def test_all_shapes_have_area_method(self):
        """Тест что все фигуры имеют метод area()."""
        circle = Circle(5)
        triangle = Triangle(3, 4, 5)
        
        assert hasattr(circle, 'area')
        assert callable(circle.area)
        assert hasattr(triangle, 'area')
        assert callable(triangle.area)
    
    def test_shape_interface(self):
        """Тест что все фигуры реализуют интерфейс Shape."""
        shapes = [Circle(5), Triangle(3, 4, 5)]
        
        for shape in shapes:
            assert isinstance(shape, Shape)
            # Проверяем что можно вызвать area() без знания типа
            area = shape.area()
            assert isinstance(area, (int, float))
            assert area > 0


class TestBackwardCompatibility:
    """Тесты обратной совместимости - старые функции должны работать."""
    
    def test_circle_area_function_still_works(self):
        """Тест что старая функция circle_area работает."""
        from geom_library import circle_area
        
        area = circle_area(5)
        assert area == math.pi * 25
    
    def test_triangle_area_function_still_works(self):
        """Тест что старая функция triangle_area работает."""
        from geom_library import triangle_area
        
        area = triangle_area(3, 4, 5)
        assert area == 6.0
    
    def test_functions_raise_same_errors(self):
        """Тест что функции выбрасывают те же ошибки."""
        from geom_library import circle_area, triangle_area
        
        with pytest.raises(ValueError):
            circle_area(-5)
        
        with pytest.raises(TypeError):
            circle_area("5")
        
        with pytest.raises(ValueError):
            triangle_area(1, 2, 10)

