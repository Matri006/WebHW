"""
Числа Фибоначчи
Генерация списка чисел Фибоначчи и возведение их в куб
"""

def fibonacci(n):
    """
    Возвращает список первых n чисел Фибоначчи, начиная с 0
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_list = [0, 1]
    for i in range(2, n):
        fib_list.append(fib_list[i-1] + fib_list[i-2])
    
    return fib_list

if __name__ == '__main__':
    n = int(input())
    fib_numbers = fibonacci(n)
    cubed_fib = list(map(lambda x: x ** 3, fib_numbers))
    
    print(cubed_fib)