# reports/median_coffee.py
from statistics import median
from typing import Dict, List, Tuple
from .base import Report

class MedianCoffeeReport(Report):
    """
    Отчёт, вычисляющий медиану трат на кофе для каждого студента.
    
    Для каждого студента собираются все значения coffee_spent,
    вычисляется медиана, затем результаты сортируются по убыванию.
    """
    
    def calculate(self, data: Dict[str, List[float]]) -> List[Tuple[str, float]]:
        """
        Вычисляет медиану трат на кофе для каждого студента.
        
        Аргументы:
            data: словарь студент -> список трат на кофе
        
        Возвращает:
            Список кортежей (студент, медиана), отсортированный по убыванию медианы.
        """
        result = []
        
        for student, values in data.items():
            if values:  # если у студента есть данные
                med = median(values)
                result.append((student, med))
        
        # Сортировка по убыванию значения (второй элемент кортежа)
        result.sort(key=lambda x: x[1], reverse=True)
        
        return result