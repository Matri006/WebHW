from log_decorator import *
"""
Средние оценки
Подсчет средних баллов каждого студента
"""
@function_logger("logs.log")
def compute_average_scores(scores):
    """
    Подсчитывает средние баллы каждого студента
    
    Параметры:
    scores -- список из X кортежей, каждый из которых содержит по N чисел
    
    Возвращает:
    Кортеж из N элементов -- средние баллы каждого студента
    """
    if not scores:
        return ()
    
    X = len(scores) 
    N = len(scores[0]) if scores else 0 

    for subject_scores in scores:
        if len(subject_scores) != N:
            raise ValueError("Все кортежи должны содержать одинаковое количество оценок")
        for score in subject_scores:
            if not isinstance(score, (int, float)):
                raise TypeError("Оценки должны быть числами")
            if score < 0 or score > 100:
                raise ValueError("Оценки должны быть в диапазоне от 0 до 100")
    
    averages = []
    for student_idx in range(N):
        total = 0
        for subject_idx in range(X):
            total += scores[subject_idx][student_idx]
        avg = total / X
        averages.append(round(avg, 1))
    
    return tuple(averages)