from log_decorator import * 
"""
Данные сотрудника
Функция возвращает строку с именем и зарплатой
"""

@function_logger("logs.log")
def show_employee(name, salary=100000):
    """
    Возвращает отформатированную строку с данными сотрудника
    
    Параметры:
    name - имя сотрудника
    salary - заработная плата (по умолчанию 100000)
    """
    if not isinstance(name, str):
        raise TypeError("Имя должно быть строкой")
    if not isinstance(salary, (int, float)):
        raise TypeError("Зарплата должна быть числом")
    if salary < 0:
        raise ValueError("Зарплата не может быть отрицательной")
    
    return f"{name}: {salary} ₽"