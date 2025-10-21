# Быстрый старт

## Установка

```bash
pip install -e .
```

## Использование

```python
from geom_library import circle_area, triangle_area

# Вычисление площади круга
area = circle_area(5)
print(f"Площадь круга: {area}")  # 78.53981633974483

# Вычисление площади треугольника
area = triangle_area(3, 4, 5)
print(f"Площадь треугольника: {area}")  # 6.0
```

## Запуск тестов

```bash
pytest
```

## Запуск примеров

```bash
python examples/basic_usage.py
```

## Сборка пакета для распространения

```bash
# Установка необходимых инструментов
pip install build

# Сборка дистрибутива
python -m build

# После сборки пакет будет в директории dist/
# Можно установить с помощью: pip install dist/geom_library-1.0.0-py3-none-any.whl
```

## Загрузка на PyPI (для публикации)

```bash
# Установка twine
pip install twine

# Проверка пакета
twine check dist/*

# Загрузка на TestPyPI (тестовый сервер)
twine upload --repository testpypi dist/*

# Загрузка на PyPI (основной сервер)
twine upload dist/*
```

