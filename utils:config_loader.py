import json
import os
from typing import Dict, Any

class ConfigLoader:
    """Класс для загрузки и управления конфигурационными настройками"""
    
    def __init__(self, config_path: str = "config.json"):
        self.config_path = config_path
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Загружает конфигурацию из JSON файла"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            print(f"Конфигурационный файл {self.config_path} не найден. Используются настройки по умолчанию.")
            return self._get_default_config()
        except json.JSONDecodeError as e:
            print(f"Ошибка чтения конфигурационного файла: {e}")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Возвращает конфигурацию по умолчанию"""
        return {
            "window_width": 800,
            "window_height": 600,
            "animation_speed": 60,
            "background_color": [25, 25, 40],
            "circle_color": [100, 200, 255],
            "triangle_color": [255, 100, 150],
            "transition_duration": 3.0,
            "circle_radius": 150,
            "triangle_radius": 180,
            "num_points": 500
        }
    
    def get(self, key: str, default=None):
        """Получает значение конфигурации по ключу"""
        return self.config.get(key, default)
    
    def __getitem__(self, key: str):
        """Позволяет обращаться к конфигурации как к словарю"""
        return self.config[key]