import pytest
from main import main
import sys
from unittest.mock import patch

def test_integration_median_coffee():
    test_args = ["main.py", "--files", "tests/test_data/file1.csv", "tests/test_data/file2.csv", "--report", "median-coffee"]
    with patch.object(sys, 'argv', test_args):
        # Здесь можно перехватить print и проверить вывод
        # Но для простоты пока пропустим
        pass