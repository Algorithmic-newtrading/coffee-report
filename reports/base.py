# reports/base.py
from abc import ABC, abstractmethod
from typing import Dict, List, Tuple

class Report(ABC):
    """
    Абстрактный базовый класс для всех отчётов.
    
    Все конкретные отчёты должны наследоваться от этого класса
    и реализовывать метод calculate().
    """
    
    @abstractmethod
    def calculate(self, data: Dict[str, List[float]]) -> List[Tuple[str, float]]:
        """
        Вычисляет отчёт на основе агрегированных данных.
        
        Аргументы:
            data: словарь, где ключ — имя студента,
                  значение — список чисел (например, траты на кофе)
        
        Возвращает:
            Список кортежей (студент, результат),
            отсортированный по убыванию результата.
        """
        pass