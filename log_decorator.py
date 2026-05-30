"""
Декоратор для логирования
Логирует информацию о вызове функции в файл
"""

import functools
import time
from datetime import datetime
import os
import json


def function_logger(log_file_path):
    """
    Декоратор для логирования вызовов функции
    
    Параметры:
    log_file_path - путь к файлу лога
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            log_dir = os.path.dirname(log_file_path)
            if log_dir and not os.path.exists(log_dir):
                os.makedirs(log_dir, exist_ok=True)
     
            start_time = datetime.now()
            start_timestamp = start_time.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
            
            try:
                result = func(*args, **kwargs)
                error = None
            except Exception as e:
                result = None
                error = e
                raise
            finally:
                end_time = datetime.now()
                end_timestamp = end_time.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
                execution_time = end_time - start_time
    
                log_entries = [
                    f"\n{func.__name__}",
                    start_timestamp,
                    f"Args: {args}" if args else "-",
                    f"Kwargs: {kwargs}" if kwargs else "-",
                    f"Return: {result}" if result is not None else "Return: -",
                    f"Error: {error}" if error else "-",
                    end_timestamp,
                    f"Execution time: {execution_time.total_seconds():.6f} seconds"
                ]
                with open(log_file_path, 'a', encoding='utf-8') as f:
                    for entry in log_entries:
                        if entry != "-": 
                            f.write(str(entry) + '\n')
                    f.write('---\n')
            
            return result
        return wrapper
    return decorator

def function_logger_json(log_file_path):
    """
    Декоратор для логирования в JSON формате 
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            log_dir = os.path.dirname(log_file_path)
            if log_dir and not os.path.exists(log_dir):
                os.makedirs(log_dir, exist_ok=True)
            
            start_time = datetime.now()
            start_timestamp = start_time.isoformat()
            
            log_entry = {
                'function': func.__name__,
                'start_time': start_timestamp,
                'args': str(args) if args else None,
                'kwargs': str(kwargs) if kwargs else None
            }
            
            try:
                result = func(*args, **kwargs)
                log_entry['return'] = str(result) if result is not None else None
                log_entry['error'] = None
            except Exception as e:
                log_entry['return'] = None
                log_entry['error'] = str(e)
                raise
            finally:
                end_time = datetime.now()
                log_entry['end_time'] = end_time.isoformat()
                log_entry['execution_time'] = (end_time - start_time).total_seconds()
                
                with open(log_file_path, 'a', encoding='utf-8') as f:
                    json.dump(log_entry, f, ensure_ascii=False)
                    f.write('\n')
            
            return result
        return wrapper
    return decorator

@function_logger('test.log')
def greeting_format(name):
    """Пример функции для логирования"""
    return f'Hello, {name}!'

if __name__ == '__main__':
    greeting_format('John')
    greeting_format('Alice')
    greeting_format('Bob')
    