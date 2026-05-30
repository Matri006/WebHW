"""
Угол между плоскостями
Вычисление угла между плоскостями, образованными точками A, B, C и B, C, D
"""

import math

class Point:
    """Точка в трехмерном пространстве"""
    
    def __init__(self, x=0, y=0, z=0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)
    
    def __sub__(self, other):
        """Вектор от other к self (self - other)"""
        return Point(
            self.x - other.x,
            self.y - other.y,
            self.z - other.z
        )
    
    def __add__(self, other):
        """Сложение векторов"""
        return Point(
            self.x + other.x,
            self.y + other.y,
            self.z + other.z
        )

    def __mul__(self, scalar):
        """Умножение вектора на скаляр"""
        return Point(
            self.x * scalar,
            self.y * scalar,
            self.z * scalar
        )
    
    def __rmul__(self, scalar):
        """Умножение скаляра на вектор"""
        return self.__mul__(scalar)

    def __repr__(self):
        return f"Point({self.x}, {self.y}, {self.z})"
    
    def cross(self, other):
        """Векторное произведение"""
        return Point(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

    def dot(self, other):
        """Скалярное произведение"""
        return self.x * other.x + self.y * other.y + self.z * other.z

    def norm(self):
        """Длина вектора"""
        return math.sqrt(self.dot(self))
    
    def normalize(self):
        """Нормализация вектора"""
        n = self.norm()
        if n == 0:
            return Point(0, 0, 0)
        return Point(self.x / n, self.y / n, self.z / n)

    def plane_angle(A, B, C, D):
        """
        Вычисляет угол между плоскостями ABC и BCD в градусах
        
        Параметры:
        A, B, C, D -- экземпляры класса Point
        
        Возвращает:
        Угол в градусах (от 0 до 180)
        """

        AB = B - A
        BC = C - B
        CD = D - C
        

        X = AB.cross(BC)
        Y = BC.cross(CD)
        

        if X.norm() == 0 or Y.norm() == 0:
            raise ValueError("Одна из плоскостей вырождена (точки коллинеарны)")
        

        cos_phi = X.dot(Y) / (X.norm() * Y.norm())
        

        cos_phi = max(-1.0, min(1.0, cos_phi))
        

        phi_rad = math.acos(cos_phi)
        phi_deg = math.degrees(phi_rad)
        
        return phi_deg