"""
Монте-Карло
Вычисление площади окружности методом Монте-Карло
"""

import random
import math

def circle_square_mk(r, n):
    """
    Вычисляет площадь окружности радиусом r методом Монте-Карло
    
    Параметры:
    r - радиус окружности
    n - количество экспериментов (точек)
    
    Возвращает:
    Приближенное значение площади
    """
    if r <= 0:
        raise ValueError("Радиус должен быть положительным")
    if n <= 0:
        raise ValueError("Количество экспериментов должно быть положительным")
    
    inside = 0
    
    for _ in range(n):
        x = random.uniform(-r, r)
        y = random.uniform(-r, r)
        if x**2 + y**2 <= r**2:
            inside += 1
    
    square_area = 4 * r**2
    circle_area = (inside / n) * square_area
    
    return circle_area

def estimate_error(r, n, num_trials=10):
    """
    Оценивает погрешность метода Монте-Карло
    """
    true_area = math.pi * r**2
    errors = []
    
    for _ in range(num_trials):
        estimated = circle_square_mk(r, n)
        error = abs(estimated - true_area)
        relative_error = error / true_area
        errors.append(relative_error)
    
    return sum(errors) / len(errors)

if __name__ == '__main__':
    r = 5 
    test_n = [100, 1000, 10000, 100000, 1000000]
    
    print(f"Истинная площадь круга радиусом {r}: π * {r}² = {math.pi * r**2:.6f}")
    print("\n" + "=" * 70)
    print("ОЦЕНКА ТОЧНОСТИ МЕТОДА МОНТЕ-КАРЛО")
    print("=" * 70)
    print(f"{'n':<12} {'Площадь':<15} {'Погрешность':<15} {'Отн. погрешность':<20}")
    print("-" * 70)
    
    for n in test_n:
        area = circle_square_mk(r, n)
        error = abs(area - math.pi * r**2)
        rel_error = error / (math.pi * r**2)
        print(f"{n:<12} {area:<15.6f} {error:<15.6f} {rel_error:<20.2%}")
    
    print("\n" + "=" * 70)
    print("КОММЕНТАРИЙ ПО ПОГРЕШНОСТИ:")
    print("=" * 70)
    print("""
    1. Погрешность метода Монте-Карло пропорциональна 1/√n.
    2. Для достижения точности в 1% требуется около 10 000 точек.
    3. Для достижения точности в 0.1% требуется около 1 000 000 точек.
    4. Скорость сходимости O(1/√n) является основной характеристикой метода.
    5. Преимущества: простота реализации, работает для любых форм.
    6. Недостатки: медленная сходимость для высокой точности.
    7. Рекомендация: для радиуса r=5 при n=10000 погрешность ~1-3%.
    """)