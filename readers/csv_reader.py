# readers/csv_reader.py
import csv
from typing import Dict, List
from pathlib import Path

def read_files(file_paths: List[str]) -> Dict[str, List[float]]:
    """
    Читает CSV-файлы и агрегирует значения coffee_spent по студентам.

    Аргументы:
        file_paths: список путей к CSV-файлам.

    Возвращает:
        Словарь, где ключ — имя студента, значение — список потраченного кофе.

    Исключения:
        FileNotFoundError: если один из файлов не существует.
        ValueError: если в файле отсутствуют нужные колонки.
    """
    data: Dict[str, List[float]] = {}

    for path_str in file_paths:
        path = Path(path_str)
        if not path.exists():
            raise FileNotFoundError(f"Файл не найден: {path}")

        with open(path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Проверяем наличие необходимых колонок
            if 'student' not in reader.fieldnames or 'coffee_spent' not in reader.fieldnames:
                raise ValueError(f"Файл {path} не содержит колонок 'student' или 'coffee_spent'")

            for row in reader:
                student = row['student'].strip()
                try:
                    coffee = float(row['coffee_spent'])
                except ValueError:
                    # Если значение не число, пропускаем строку
                    continue
                    
                if student not in data:
                    data[student] = []
                data[student].append(coffee)

    return data