"""
Сумма и разность
Функция возвращает сумму и разность двух чисел
"""

def sum_and_sub(a, b):
    """
    Возвращает кортеж (сумма, разность) двух чисел
    
    Параметры:
    a, b - действительные числа
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Оба аргумента должны быть числами")
    
    return (a + b, a - b)