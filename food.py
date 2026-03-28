import random
from config import GameConfig

class Food:
    """食物类，管理食物的生成和位置"""
    
    def __init__(self):
        self.config = GameConfig()
        self.position = (0, 0)
        self.generate_new()
    
    def generate_new(self, snake_body=None):
        """生成新的食物位置，避免生成在蛇身上"""
        grid_width, grid_height = self.config.get_grid_count()
        
        while True:
            x = random.randint(0, grid_width - 1)
            y = random.randint(0, grid_height - 1)
            
            # 如果提供了蛇的身体，检查是否生成在蛇身上
            if snake_body is None or (x, y) not in snake_body:
                self.position = (x, y)
                break
    
    def get_position(self):
        """获取食物位置"""
        return self.position
