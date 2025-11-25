import pygame
import math
from typing import List, Tuple
from .polar_shape import PolarShape

class ShapeTransformer(PolarShape):
    """
    Класс для анимированного преобразования круга в треугольник
    """
    
    def __init__(self, center_x: float, center_y: float, config):
        super().__init__(center_x, center_y)
        self.config = config
        self.progress = 0.0  # 0.0 = круг, 1.0 = треугольник
        self.animation_direction = 1  # 1 для вперед, -1 для назад
        
        # Цвета
        self.circle_color = tuple(self.config.get("circle_color", [100, 200, 255]))
        self.triangle_color = tuple(self.config.get("triangle_color", [255, 100, 150]))
    
    def update(self, dt: float):
        """
        Обновляет прогресс анимации
        
        Args:
            dt: время, прошедшее с последнего обновления (в секундах)
        """
        animation_speed = 1.0 / self.config.get("transition_duration", 3.0)
        self.progress += self.animation_direction * animation_speed * dt
        
        # Ограничиваем прогресс и меняем направление при достижении границ
        if self.progress >= 1.0:
            self.progress = 1.0
            self.animation_direction = -1
        elif self.progress <= 0.0:
            self.progress = 0.0
            self.animation_direction = 1
    
    def get_current_points(self) -> List[Tuple[float, float]]:
        """
        Получает текущие точки формы на основе прогресса анимации
        
        Returns:
            Список координат текущей формы
        """
        num_points = self.config.get("num_points", 500)
        circle_radius = self.config.get("circle_radius", 150)
        triangle_radius = self.config.get("triangle_radius", 180)
        
        # Интерполируем между кругом и треугольником
        circle_points = self.get_circle_points(circle_radius, num_points)
        triangle_points = self.get_triangle_points(triangle_radius, num_points)
        
        # Линейная интерполяция между точками
        current_points = []
        for i in range(num_points):
            circle_x, circle_y = circle_points[i]
            triangle_x, triangle_y = triangle_points[i]
            
            # Интерполяция координат
            x = circle_x + (triangle_x - circle_x) * self.progress
            y = circle_y + (triangle_y - circle_y) * self.progress
            
            current_points.append((x, y))
        
        return current_points
    
    def get_current_color(self) -> Tuple[int, int, int]:
        """
        Получает текущий цвет формы на основе прогресса анимации
        
        Returns:
            Текущий цвет RGB
        """
        # Интерполяция цвета
        r = int(self.circle_color[0] + (self.triangle_color[0] - self.circle_color[0]) * self.progress)
        g = int(self.circle_color[1] + (self.triangle_color[1] - self.circle_color[1]) * self.progress)
        b = int(self.circle_color[2] + (self.triangle_color[2] - self.circle_color[2]) * self.progress)
        
        return (r, g, b)
    
    def draw(self, surface: pygame.Surface):
        """
        Рисует текущую форму на поверхности
        
        Args:
            surface: поверхность Pygame для рисования
        """
        points = self.get_current_points()
        color = self.get_current_color()
        
        if len(points) >= 3:
            # Рисуем заполненный многоугольник
            pygame.draw.polygon(surface, color, points)
            
            # Рисуем контур для лучшей видимости
            pygame.draw.polygon(surface, (255, 255, 255), points, 2)