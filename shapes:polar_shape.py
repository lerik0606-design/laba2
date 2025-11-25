import math
import pygame
from typing import List, Tuple

class PolarShape:
    """
    Базовый класс для работы с формами в полярных координатах
    """
    
    def __init__(self, center_x: float, center_y: float):
        self.center_x = center_x
        self.center_y = center_y
    
    def get_circle_points(self, radius: float, num_points: int) -> List[Tuple[float, float]]:
        """
        Генерирует точки круга в полярных координатах
        
        Args:
            radius: радиус круга
            num_points: количество точек для аппроксимации круга
            
        Returns:
            Список координат (x, y) точек круга
        """
        points = []
        for i in range(num_points):
            # Угол в радианах (от 0 до 2π)
            theta = 2 * math.pi * i / num_points
            
            # Преобразование из полярных в декартовы координаты
            x = self.center_x + radius * math.cos(theta)
            y = self.center_y + radius * math.sin(theta)
            
            points.append((x, y))
        
        return points
    
    def get_triangle_points(self, radius: float, num_points: int) -> List[Tuple[float, float]]:
        """
        Генерирует точки треугольника в полярных координатах
        
        Args:
            radius: радиус описанной окружности
            num_points: количество точек для аппроксимации треугольника
            
        Returns:
            Список координат (x, y) точек треугольника
        """
        points = []
        
        for i in range(num_points):
            # Угол в радианах
            theta = 2 * math.pi * i / num_points
            
            # Для треугольника используем радиус, зависящий от угла
            # Это создает три "стороны" с разными радиусами
            triangle_radius = self._triangle_radius_function(theta, radius)
            
            # Преобразование в декартовы координаты
            x = self.center_x + triangle_radius * math.cos(theta)
            y = self.center_y + triangle_radius * math.sin(theta)
            
            points.append((x, y))
        
        return points
    
    def _triangle_radius_function(self, theta: float, base_radius: float) -> float:
        """
        Функция радиуса для треугольника в полярных координатах
        
        Args:
            theta: угол в полярных координатах
            base_radius: базовый радиус
            
        Returns:
            Радиус для заданного угла, формирующий треугольник
        """
        # Нормализуем угол от 0 до 2π
        theta = theta % (2 * math.pi)
        
        # Углы вершин треугольника (смещенные для лучшего отображения)
        vertex_angles = [math.pi/2, 7*math.pi/6, 11*math.pi/6]
        
        # Находим ближайшую вершину
        closest_vertex = min(vertex_angles, key=lambda v: self._angle_distance(theta, v))
        
        # Интерполируем радиус между вершинами
        # У вершины радиус максимальный, между вершинами - минимальный
        min_radius = base_radius * 0.5
        max_radius = base_radius
        
        # Вычисляем расстояние до ближайшей вершины
        dist_to_vertex = self._angle_distance(theta, closest_vertex)
        
        # Нормализуем расстояние (максимальное расстояние между вершинами = 2π/3)
        normalized_dist = dist_to_vertex / (2 * math.pi / 3)
        
        # Квадратичная интерполяция для плавных переходов
        if normalized_dist <= 0.5:
            t = 2 * normalized_dist
            radius = max_radius - (max_radius - min_radius) * (t ** 2)
        else:
            t = 2 * (normalized_dist - 0.5)
            radius = min_radius + (max_radius - min_radius) * (t ** 2)
        
        return radius
    
    def _angle_distance(self, angle1: float, angle2: float) -> float:
        """
        Вычисляет минимальное расстояние между двумя углами
        
        Args:
            angle1, angle2: углы в радианах
            
        Returns:
            Минимальное расстояние между углами
        """
        diff = abs(angle1 - angle2)
        return min(diff, 2 * math.pi - diff)