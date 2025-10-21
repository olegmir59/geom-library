# Geom Library

Современная объектно-ориентированная библиотека для вычисления площади геометрических фигур на Python.

## Возможности

### Основной функционал
- ✅ Вычисление площади круга по радиусу
- ✅ Вычисление площади треугольника по трем сторонам (формула Герона)
- ✅ Проверка на прямоугольность треугольника
- ✅ Полиморфное вычисление площади без знания типа фигуры в compile-time
- ✅ Легкость добавления новых фигур через наследование

### Качество кода
- ✅ Объектно-ориентированная архитектура с абстрактным базовым классом
- ✅ Валидация входных данных
- ✅ Подробные сообщения об ошибках
- ✅ Типизация (type hints)
- ✅ Полное покрытие юнит-тестами (60 тестов, 95% покрытие кода)
- ✅ Обратная совместимость с функциональным API

## Установка

### Из исходного кода

```bash
git clone https://github.com/yourusername/geom-library.git
cd geom-library
pip install -e .
```

### Для разработки

```bash
pip install -e ".[dev]"
```

## Использование

### Рекомендуемый объектно-ориентированный API

```python
from geom_library import Circle, Triangle, calculate_area

# Создание круга
circle = Circle(5)
print(f"Площадь круга: {circle.area()}")  # 78.54
print(f"Длина окружности: {circle.circumference()}")  # 31.42

# Создание треугольника
triangle = Triangle(3, 4, 5)
print(f"Площадь треугольника: {triangle.area()}")  # 6.0
print(f"Периметр: {triangle.perimeter()}")  # 12.0

# Проверка на прямоугольность
print(f"Прямоугольный? {triangle.is_right_angled()}")  # True

# Дополнительные проверки
triangle2 = Triangle(5, 5, 5)
print(f"Равносторонний? {triangle2.is_equilateral()}")  # True
print(f"Равнобедренный? {triangle2.is_isosceles()}")  # True
```

### Полиморфное вычисление площади

```python
from geom_library import Circle, Triangle, calculate_area

# Работа с фигурами без знания их типа в compile-time
shapes = [
    Circle(5),
    Triangle(3, 4, 5),
    Circle(10),
]

# Вычисляем площадь для всех фигур одинаково
for shape in shapes:
    area = calculate_area(shape)
    print(f"{shape}: площадь = {area:.2f}")
```

### Функциональный API (обратная совместимость)

```python
from geom_library import circle_area, triangle_area

# Старый API все еще работает
area = circle_area(5)  # 78.54
area = triangle_area(3, 4, 5)  # 6.0
```

### Обработка ошибок

Библиотека валидирует входные данные и выбрасывает информативные исключения:

```python
from geom_library import circle_area, triangle_area

# Отрицательный радиус
try:
    circle_area(-5)
except ValueError as e:
    print(e)  # Радиус должен быть положительным числом, получено: -5

# Невалидный тип
try:
    circle_area("5")
except TypeError as e:
    print(e)  # Радиус должен быть числом, получено: str

# Невалидный треугольник (не выполняется неравенство треугольника)
try:
    triangle_area(1, 2, 10)
except ValueError as e:
    print(e)  # Стороны не образуют валидный треугольник...
```

## API Документация

### Классы

#### `Shape` (абстрактный базовый класс)

Базовый класс для всех геометрических фигур.

**Абстрактные методы:**
- `area() -> float`: Вычисляет площадь фигуры

---

#### `Circle(radius)`

Класс, представляющий круг.

**Параметры:**
- `radius` (int | float): Радиус круга (должен быть положительным числом)

**Свойства:**
- `radius`: Радиус круга

**Методы:**
- `area() -> float`: Вычисляет площадь круга (π × r²)
- `circumference() -> float`: Вычисляет длину окружности (2 × π × r)
- `diameter() -> float`: Вычисляет диаметр (2 × r)

**Исключения:**
- `ValueError`: Если радиус отрицательный или равен нулю
- `TypeError`: Если радиус не является числом

---

#### `Triangle(side_a, side_b, side_c)`

Класс, представляющий треугольник.

**Параметры:**
- `side_a` (int | float): Длина первой стороны
- `side_b` (int | float): Длина второй стороны
- `side_c` (int | float): Длина третьей стороны

**Свойства:**
- `a`, `b`, `c`: Стороны треугольника
- `sides`: Кортеж из трех сторон

**Методы:**
- `area() -> float`: Вычисляет площадь по формуле Герона
- `perimeter() -> float`: Вычисляет периметр
- `is_right_angled(tolerance=1e-9) -> bool`: Проверяет, является ли треугольник прямоугольным
- `is_equilateral(tolerance=1e-9) -> bool`: Проверяет, является ли равносторонним
- `is_isosceles(tolerance=1e-9) -> bool`: Проверяет, является ли равнобедренным

**Исключения:**
- `ValueError`: Если стороны не образуют валидный треугольник
- `TypeError`: Если хотя бы одна из сторон не является числом

**Формула Герона:** S = √[p × (p - a) × (p - b) × (p - c)], где p = (a + b + c) / 2

**Проверка прямоугольности:** Использует теорему Пифагора (a² + b² = c²)

---

### Функции

#### `calculate_area(shape: Shape) -> float`

Вычисляет площадь любой фигуры без знания её типа в compile-time.
Демонстрирует полиморфизм.

**Параметры:**
- `shape`: Любая фигура, наследующая `Shape`

**Возвращает:**
- `float`: Площадь фигуры

---

#### Функциональный API (устаревший, для обратной совместимости)

**`circle_area(radius)`** и **`triangle_area(side_a, side_b, side_c)`**

Эти функции сохранены для обратной совместимости, но рекомендуется использовать классы `Circle` и `Triangle`.

## Разработка

### Установка зависимостей для разработки

```bash
pip install -r requirements-dev.txt
```

### Запуск тестов

```bash
# Запуск всех тестов
pytest

# Запуск с отчетом о покрытии
pytest --cov=geom_library --cov-report=html

# Запуск конкретного теста
pytest tests/test_shapes.py::TestCircleArea::test_circle_area_positive_integer
```

### Структура проекта

```
geom-library/
├── geom_library/              # Основной пакет
│   ├── __init__.py            # Инициализация пакета и экспорт API
│   ├── base.py                # Абстрактный базовый класс Shape
│   ├── circle.py              # Класс Circle
│   ├── triangle.py            # Класс Triangle
│   └── shapes.py              # Функции для обратной совместимости
├── tests/                     # Тесты (60 тестов, 95% покрытие)
│   ├── __init__.py
│   ├── test_shapes.py         # Тесты для функций
│   └── test_classes.py        # Тесты для классов
├── examples/                  # Примеры использования
│   ├── basic_usage.py         # Базовые примеры
│   ├── oop_usage.py           # Примеры ООП API
│   └── extending_library.py   # Пример расширения библиотеки
├── setup.py                   # Установочный скрипт
├── pyproject.toml             # Конфигурация проекта
├── requirements-dev.txt       # Зависимости для разработки
├── README.md                  # Документация
├── QUICKSTART.md              # Быстрый старт
└── LICENSE                    # MIT лицензия
```

## Требования

- Python >= 3.7
- Зависимости: нет (используется только стандартная библиотека)

## Лицензия

MIT License - см. файл [LICENSE](LICENSE)

## Автор

Your Name (your.email@example.com)

## Вклад в проект

Приветствуются pull requests! Для серьезных изменений, пожалуйста, сначала откройте issue для обсуждения предлагаемых изменений.

Пожалуйста, убедитесь, что обновили тесты соответствующим образом.

## Расширение библиотеки

Благодаря объектно-ориентированной архитектуре, добавление новых фигур чрезвычайно просто:

```python
from geom_library import Shape

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

# И всё! Новая фигура готова к использованию
rect = Rectangle(5, 10)
print(rect.area())  # 50

# Работает с полиморфными функциями
from geom_library import calculate_area
print(calculate_area(rect))  # 50
```

См. `examples/extending_library.py` для более подробных примеров.

## История изменений

### Версия 2.0.0 (текущая)
- ✨ **Объектно-ориентированная архитектура** с абстрактным базовым классом `Shape`
- ✨ Классы `Circle` и `Triangle` для работы с фигурами
- ✨ Метод `is_right_angled()` для проверки прямоугольности треугольника
- ✨ Дополнительные методы: `is_equilateral()`, `is_isosceles()`, `perimeter()`, `circumference()`
- ✨ Полиморфная функция `calculate_area()` для работы с любыми фигурами
- ✨ Легкость расширения новыми фигурами
- ✅ 60 юнит-тестов (42 новых)
- ✅ 95% покрытие кода
- ✅ Обратная совместимость с функциональным API версии 1.0.0

### Версия 1.0.0
- Первый релиз
- Функция вычисления площади круга
- Функция вычисления площади треугольника (формула Герона)
- Полная валидация входных данных
- Комплексный набор тестов

