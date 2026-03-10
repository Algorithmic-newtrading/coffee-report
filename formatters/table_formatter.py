# formatters/table_formatter.py
from typing import List, Tuple
from tabulate import tabulate

def format_table(data: List[Tuple[str, float]], report_name: str) -> str:
    """
    Форматирует данные в виде таблицы для вывода в консоль.
    
    Аргументы:
        data: список кортежей (студент, значение)
        report_name: название отчёта (например, 'median-coffee')
    
    Возвращает:
        Строку с отформатированной таблицей
    """
    if not data:
        return "Нет данных для отображения"
    
    # Преобразуем название отчёта в заголовок столбца
    # median-coffee -> median_coffee
    column_name = report_name.replace('-', '_')
    
    headers = ["student", column_name]
    
    # Округляем значения до целых, как в примере
    table_data = [(student, round(value)) for student, value in data]
    
    # Используем формат "grid" для рамок, как в примере
    return tabulate(table_data, headers=headers, tablefmt="grid")