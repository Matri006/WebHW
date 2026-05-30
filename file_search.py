"""
Рекурсивный поиск файла
Поиск файла относительно директории программы
"""

import os
import sys


def find_file_recursive(target_filename, current_dir):
    """
    Рекурсивный поиск файла
    """
    try:
        for item in os.listdir(current_dir):
            full_path = os.path.join(current_dir, item)
            
            if os.path.isfile(full_path) and item == target_filename:
                return full_path
            
            if os.path.isdir(full_path):
                result = find_file_recursive(target_filename, full_path)
                if result:
                    return result
    except PermissionError:
        pass
    
    return None

def read_first_lines(filepath, num_lines=5):
    """
    Читает первые num_lines строк из файла
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = []
            for i, line in enumerate(f):
                if i >= num_lines:
                    break
                lines.append(line.rstrip('\n'))
            return lines
    except Exception as e:
        return [f"Ошибка чтения файла: {e}"]

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Использование: python file_search.py <имя_файла>")
        sys.exit(1)
    
    target_file = sys.argv[1]
    start_dir = os.path.dirname(os.path.abspath(__file__))
    found_path = find_file_recursive(target_file, start_dir)
    
    if found_path:
        print(f"Файл найден: {found_path}")
        print("\nПервые 5 строк:")
        print("-" * 40)
        lines = read_first_lines(found_path)
        for line in lines:
            print(line)
        if not lines:
            print("<файл пуст>")
    else:
        print(f"Файл '{target_file}' не найден")