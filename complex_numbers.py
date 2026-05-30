"""
Комплексные числа
Операции с комплексными числами и форматированный вывод
"""

import math

class Complex:
    """Класс для работы с комплексными числами"""
    
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return Complex(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return Complex(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other):
        real = self.real * other.real - self.imag * other.imag
        imag = self.real * other.imag + self.imag * other.real
        return Complex(real, imag)
    
    def __truediv__(self, other):
        denominator = other.real**2 + other.imag**2
        if denominator == 0:
            raise ZeroDivisionError("Деление на ноль")
        real = (self.real * other.real + self.imag * other.imag) / denominator
        imag = (self.imag * other.real - self.real * other.imag) / denominator
        return Complex(real, imag)
    
    def mod(self):
        """Модуль комплексного числа"""
        return math.sqrt(self.real**2 + self.imag**2)
    
    def __str__(self):
        """Форматированный вывод с точностью до 2 знаков"""
        real_part = f"{self.real:.2f}"
        imag_part = f"{abs(self.imag):.2f}"
        
        if self.imag >= 0:
            return f"{real_part}+{imag_part}i"
        else:
            return f"{real_part}-{imag_part}i"

if __name__ == '__main__':
    c_real, c_imag = map(float, input().split())
    C = Complex(c_real, c_imag)
    d_real, d_imag = map(float, input().split())
    D = Complex(d_real, d_imag)
    print(C + D)
    print(C - D)
    print(C * D)
    print(C / D)
    print(f"{C.mod():.2f}+0.00i")
    print(f"{D.mod():.2f}+0.00i")