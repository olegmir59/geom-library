"""
Тесты для модуля shapes.
"""

import math
import pytest
from geom_library import circle_area, triangle_area


class TestCircleArea:
    """Тесты для функции вычисления площади круга."""
    
    def test_circle_area_positive_integer(self):
        """Тест с положительным целым радиусом."""
        result = circle_area(5)
        expected = math.pi * 25
        assert result == expected
    
    def test_circle_area_positive_float(self):
        """Тест с положительным дробным радиусом."""
        result = circle_area(3.5)
        expected = math.pi * 3.5 ** 2
        assert result == expected
    
    def test_circle_area_one(self):
        """Тест с радиусом равным 1."""
        result = circle_area(1)
        expected = math.pi
        assert result == expected
    
    def test_circle_area_negative_radius(self):
        """Тест с отрицательным радиусом - должно выбросить ValueError."""
        with pytest.raises(ValueError, match="Радиус должен быть положительным числом"):
            circle_area(-5)
    
    def test_circle_area_zero_radius(self):
        """Тест с нулевым радиусом - должно выбросить ValueError."""
        with pytest.raises(ValueError, match="Радиус должен быть положительным числом"):
            circle_area(0)
    
    def test_circle_area_invalid_type_string(self):
        """Тест с невалидным типом (строка) - должно выбросить TypeError."""
        with pytest.raises(TypeError, match="Радиус должен быть числом"):
            circle_area("5")
    
    def test_circle_area_invalid_type_none(self):
        """Тест с невалидным типом (None) - должно выбросить TypeError."""
        with pytest.raises(TypeError, match="Радиус должен быть числом"):
            circle_area(None)


class TestTriangleArea:
    """Тесты для функции вычисления площади треугольника."""
    
    def test_triangle_area_right_triangle(self):
        """Тест с прямоугольным треугольником 3-4-5."""
        result = triangle_area(3, 4, 5)
        expected = 6.0
        assert result == expected
    
    def test_triangle_area_equilateral(self):
        """Тест с равносторонним треугольником."""
        result = triangle_area(5, 5, 5)
        # Для равностороннего треугольника со стороной a: S = (a^2 * sqrt(3)) / 4
        expected = (5 ** 2 * math.sqrt(3)) / 4
        assert math.isclose(result, expected, rel_tol=1e-9)
    
    def test_triangle_area_isosceles(self):
        """Тест с равнобедренным треугольником."""
        result = triangle_area(5, 5, 6)
        # Используем формулу Герона
        s = (5 + 5 + 6) / 2
        expected = math.sqrt(s * (s - 5) * (s - 5) * (s - 6))
        assert math.isclose(result, expected, rel_tol=1e-9)
    
    def test_triangle_area_float_sides(self):
        """Тест с дробными сторонами."""
        result = triangle_area(3.5, 4.5, 5.5)
        s = (3.5 + 4.5 + 5.5) / 2
        expected = math.sqrt(s * (s - 3.5) * (s - 4.5) * (s - 5.5))
        assert math.isclose(result, expected, rel_tol=1e-9)
    
    def test_triangle_area_invalid_triangle_sum_equal(self):
        """Тест с невалидным треугольником (сумма двух сторон равна третьей)."""
        with pytest.raises(ValueError, match="Стороны не образуют валидный треугольник"):
            triangle_area(1, 2, 3)
    
    def test_triangle_area_invalid_triangle_sum_less(self):
        """Тест с невалидным треугольником (сторона больше суммы двух других)."""
        with pytest.raises(ValueError, match="Стороны не образуют валидный треугольник"):
            triangle_area(1, 2, 10)
    
    def test_triangle_area_negative_side(self):
        """Тест с отрицательной стороной - должно выбросить ValueError."""
        with pytest.raises(ValueError, match="должна быть положительным числом"):
            triangle_area(-3, 4, 5)
    
    def test_triangle_area_zero_side(self):
        """Тест с нулевой стороной - должно выбросить ValueError."""
        with pytest.raises(ValueError, match="должна быть положительным числом"):
            triangle_area(0, 4, 5)
    
    def test_triangle_area_invalid_type_string(self):
        """Тест с невалидным типом (строка) - должно выбросить TypeError."""
        with pytest.raises(TypeError, match="должна быть числом"):
            triangle_area("3", 4, 5)
    
    def test_triangle_area_invalid_type_none(self):
        """Тест с невалидным типом (None) - должно выбросить TypeError."""
        with pytest.raises(TypeError, match="должна быть числом"):
            triangle_area(3, None, 5)
    
    def test_triangle_area_large_triangle(self):
        """Тест с большим треугольником."""
        result = triangle_area(100, 150, 200)
        s = (100 + 150 + 200) / 2
        expected = math.sqrt(s * (s - 100) * (s - 150) * (s - 200))
        assert math.isclose(result, expected, rel_tol=1e-9)

