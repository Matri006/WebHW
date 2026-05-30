"""
Обработка списка
Оригинальная функция, версия с list comprehension и функция-генератор
"""

import time
from typing import List, Generator

def process_list(arr: List[int]) -> List[int]:
    """
    Оригинальная функция обработки списка
    """
    result = []
    for x in arr:
        if x % 2 == 0:
            x = x * 2
        else:
            x = x * 3
        result.append(x)
    return result

def process_list_lc(arr: List[int]) -> List[int]:
    """
    Реализация с использованием list comprehension
    """
    return [x * 2 if x % 2 == 0 else x * 3 for x in arr]

def process_list_gen(arr: List[int]) -> Generator[int, None, None]:
    """
    Функция-генератор с аналогичной функциональностью
    """
    for x in arr:
        if x % 2 == 0:
            yield x * 2
        else:
            yield x * 3

if __name__ == '__main__':

    import random
    
    test_sizes = [10, 100, 500, 1000]
    
    print("Сравнение скорости обработки списка:")
    print("-" * 80)
    print(f"{'Размер':<15} {'Оригинал (сек)':<20} {'List Comp (сек)':<20} {'Генератор (сек)':<20}")
    print("-" * 80)
    
    for size in test_sizes:
        arr = [random.randint(1, 100) for _ in range(size)]
        

        start = time.perf_counter()
        process_list(arr)
        orig_time = time.perf_counter() - start
        

        start = time.perf_counter()
        process_list_lc(arr)
        lc_time = time.perf_counter() - start
        

        start = time.perf_counter()
        list(process_list_gen(arr))
        gen_time = time.perf_counter() - start
        
        print(f"{size:<15} {orig_time:<20.10f} {lc_time:<20.10f} {gen_time:<20.10f}")
    
    print("\n" + "=" * 80)
    print("КОММЕНТАРИЙ ПО СКОРОСТИ РАБОТЫ:")
    print("=" * 80)
    print("""
    1. List comprehension работает быстрее оригинального цикла for с append,
       так как реализован на уровне C и оптимизирован для создания списков.
    2. Генератор создает элементы "лениво", поэтому он быстрее при создании,
       но если преобразовывать его в список, общее время может быть сопоставимо.
    3. Преимущества генератора:
       - Экономия памяти при работе с большими данными
       - Возможность обработки бесконечных последовательностей
       - "Ленивые" вычисления
    4. Для данной задачи (len(arr) ≤ 1000) list comprehension - оптимальный выбор
       по скорости при полной обработке данных.
    """)