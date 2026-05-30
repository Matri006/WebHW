"""
Аргументы командной строки
Программа принимает числа как аргументы командной строки и выводит их сумму
"""

import sys

def my_sum(*args):
    """
    Возвращает сумму произвольного количества чисел
    """
    return sum(args)

def main():
    """Основная функция программы"""
    try:
        numbers = [float(arg) for arg in sys.argv[1:]]
        result = my_sum(*numbers)
        if all(num.is_integer() for num in numbers):
            print(int(result))
        else:
            print(result)
    except ValueError:
        print("Ошибка: все аргументы должны быть числами")
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()