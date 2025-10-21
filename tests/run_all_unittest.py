"""
Запуск всех юнит-тестов на unittest.

Использование:
    python tests/run_all_unittest.py
    
Или из корня проекта:
    python -m unittest discover tests "*_unittest.py" -v
"""

import unittest
import sys


if __name__ == '__main__':
    # Автоматически находим все тесты в файлах *_unittest.py
    loader = unittest.TestLoader()
    start_dir = 'tests'
    pattern = '*_unittest.py'
    
    suite = loader.discover(start_dir, pattern=pattern)
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Выводим статистику
    print("\n" + "=" * 70)
    print(f"Всего тестов: {result.testsRun}")
    print(f"Успешно: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Ошибок: {len(result.failures)}")
    print(f"Исключений: {len(result.errors)}")
    print("=" * 70)
    
    # Возвращаем код выхода 0 если все тесты прошли, иначе 1
    sys.exit(0 if result.wasSuccessful() else 1)

