# tests/test_reader.py
import pytest
import tempfile
import csv
import os
from readers.csv_reader import read_files

def test_read_single_file():
    """Тест чтения одного файла с несколькими студентами."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['student', 'coffee_spent', 'exam'])
        writer.writerow(['Иван', '100', 'math'])
        writer.writerow(['Иван', '200', 'math'])
        writer.writerow(['Мария', '150', 'math'])
        temp_path = f.name

    try:
        result = read_files([temp_path])
        assert result == {'Иван': [100.0, 200.0], 'Мария': [150.0]}
    finally:
        os.unlink(temp_path)

def test_read_multiple_files():
    """Тест чтения нескольких файлов с объединением данных."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f1:
        w1 = csv.writer(f1)
        w1.writerow(['student', 'coffee_spent'])
        w1.writerow(['Иван', '100'])
        path1 = f1.name

    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f2:
        w2 = csv.writer(f2)
        w2.writerow(['student', 'coffee_spent'])
        w2.writerow(['Иван', '200'])
        w2.writerow(['Мария', '300'])
        path2 = f2.name

    try:
        result = read_files([path1, path2])
        assert result == {'Иван': [100.0, 200.0], 'Мария': [300.0]}
    finally:
        os.unlink(path1)
        os.unlink(path2)

def test_file_not_found():
    """Тест ошибки при отсутствии файла."""
    with pytest.raises(FileNotFoundError, match="Файл не найден"):
        read_files(["non_existent_file.csv"])

def test_missing_columns():
    """Тест ошибки при отсутствии нужных колонок."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['wrong_column', 'data'])
        writer.writerow(['value1', 'value2'])
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="не содержит колонок 'student' или 'coffee_spent'"):
            read_files([temp_path])
    finally:
        os.unlink(temp_path)

def test_empty_file():
    """Тест обработки пустого файла (только заголовки)."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['student', 'coffee_spent'])
        temp_path = f.name

    try:
        result = read_files([temp_path])
        assert result == {}  # Пустой словарь
    finally:
        os.unlink(temp_path)

def test_invalid_coffee_value():
    """Тест пропуска строк с некорректными значениями coffee_spent."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['student', 'coffee_spent'])
        writer.writerow(['Иван', '100'])
        writer.writerow(['Иван', 'не число'])
        writer.writerow(['Мария', '200'])
        temp_path = f.name

    try:
        result = read_files([temp_path])
        assert result == {'Иван': [100.0], 'Мария': [200.0]}
    finally:
        os.unlink(temp_path)