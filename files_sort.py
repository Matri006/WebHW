"""
Сортировка файлов
Программа выводит файлы в директории, сгруппированные по расширению
"""

import os
import sys
from pathlib import Path

def get_files_by_extension(directory_path):
    """
    Возвращает словарь {расширение: [список файлов]} для указанной директории
    """
    files_by_ext = {}
    
    try:
        for item in os.listdir(directory_path):
            full_path = os.path.join(directory_path, item)
            if os.path.isfile(full_path):
                ext = os.path.splitext(item)[1].lower()
                ext_key = ext if ext else "no_extension"
                
                if ext_key not in files_by_ext:
                    files_by_ext[ext_key] = []
                files_by_ext[ext_key].append(item)
        for ext in files_by_ext:
            files_by_ext[ext].sort()
            
    except FileNotFoundError:
        print(f"Ошибка: Директория '{directory_path}' не найдена")
        sys.exit(1)
    except PermissionError:
        print(f"Ошибка: Нет прав доступа к директории '{directory_path}'")
        sys.exit(1)
    
    return files_by_ext

def print_sorted_files(files_by_ext):
    """
    Выводит файлы, сгруппированные по расширению и отсортированные лексикографически
    """
    sorted_extensions = sorted(files_by_ext.keys())
    
    for ext in sorted_extensions:
        for filename in files_by_ext[ext]:
            print(filename)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Использование: python files_sort.py <путь_к_директории>")
        sys.exit(1)
    
    directory = sys.argv[1]
    files_by_ext = get_files_by_extension(directory)
    print_sorted_files(files_by_ext)