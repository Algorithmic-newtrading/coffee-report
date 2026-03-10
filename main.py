# main.py (обновлённый)
import argparse
import sys
import os
from readers.csv_reader import read_files
from reports.median_coffee import MedianCoffeeReport
from formatters.table_formatter import format_table

REPORTS = {
    "median-coffee": MedianCoffeeReport,
}

def check_files_exist(file_paths):
    """Проверяет, существуют ли все указанные файлы."""
    missing_files = []
    for file_path in file_paths:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    return missing_files

def main():
    parser = argparse.ArgumentParser(
        description="Генерация отчётов по данным студентов из CSV-файлов"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Список CSV-файлов для обработки"
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Тип отчёта (например, median-coffee)"
    )
    
    args = parser.parse_args()
    
    # 1. Проверяем существование файлов
    missing_files = check_files_exist(args.files)
    if missing_files:
        print("Ошибка: следующие файлы не найдены:", file=sys.stderr)
        for f in missing_files:
            print(f"  - {f}", file=sys.stderr)
        sys.exit(1)
    
    # 2. Проверяем существование отчёта
    if args.report not in REPORTS:
        print(f"Ошибка: неизвестный тип отчёта '{args.report}'", file=sys.stderr)
        print(f"Доступные отчёты: {', '.join(REPORTS.keys())}", file=sys.stderr)
        sys.exit(1)
    
    # 3. Читаем файлы
    try:
        data = read_files(args.files)
    except Exception as e:
        print(f"Ошибка при чтении файлов: {e}", file=sys.stderr)
        sys.exit(1)
    
    # 4. Проверяем, есть ли данные
    if not data:
        print("Предупреждение: нет данных для обработки (файлы пусты или не содержат валидных записей)", file=sys.stderr)
        print("Результат: пустой отчёт")
        return
    
    # 5. Создаём отчёт и вычисляем результат
    report_class = REPORTS[args.report]
    report = report_class()
    result = report.calculate(data)
    
    # 6. Проверяем результат
    if not result:
        print("Предупреждение: отчёт не содержит данных (возможно, у студентов нет валидных записей)", file=sys.stderr)
        return
    
    # 7. Выводим таблицу
    table = format_table(result, args.report)
    print(table)

if __name__ == "__main__":
    main()