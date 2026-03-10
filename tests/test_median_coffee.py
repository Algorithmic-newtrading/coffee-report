# tests/test_median_coffee.py
import pytest
from reports.median_coffee import MedianCoffeeReport

def test_median_calculation():
    """Тест вычисления медианы."""
    data = {
        'Иван': [100, 200, 300],
        'Мария': [150, 250],
        'Петр': [50]
    }
    report = MedianCoffeeReport()
    result = report.calculate(data)
    
    # Преобразуем в словарь для удобства проверки
    result_dict = dict(result)
    
    assert result_dict['Иван'] == 200
    assert result_dict['Мария'] == 200
    assert result_dict['Петр'] == 50

def test_sorting_descending():
    """Тест сортировки по убыванию."""
    data = {
        'A': [10],
        'B': [30],
        'C': [20]
    }
    report = MedianCoffeeReport()
    result = report.calculate(data)
    
    # Проверяем порядок
    assert result[0][0] == 'B'  # 30
    assert result[1][0] == 'C'  # 20
    assert result[2][0] == 'A'  # 10

def test_empty_student_data():
    """Тест обработки студента без данных."""
    data = {
        'Иван': [100, 200],
        'Мария': []  # Пустой список
    }
    report = MedianCoffeeReport()
    result = report.calculate(data)
    
    assert len(result) == 1
    assert result[0][0] == 'Иван'

def test_single_value():
    """Тест с одним значением."""
    data = {
        'Иван': [42]
    }
    report = MedianCoffeeReport()
    result = report.calculate(data)
    
    assert result[0][1] == 42

def test_even_number_of_values():
    """Тест с чётным количеством значений (медиана = среднее двух центральных)."""
    data = {
        'Иван': [10, 20, 30, 40]  # медиана = 25
    }
    report = MedianCoffeeReport()
    result = report.calculate(data)
    
    assert result[0][1] == 25