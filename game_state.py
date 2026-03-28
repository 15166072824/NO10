from singleton import Singleton
from config import GameConfig

class GameState(metaclass=Singleton):
    """游戏状态管理类（单例）"""
    
    def __init__(self):
        self.config = GameConfig()
        self.score = 0
        self.current_speed = self.config.INITIAL_SPEED
        self.game_over = False
        self.paused = False
    
    def add_score(self, points=10):
        """增加分数并更新速度"""
        self.score += points
        # 根据分数增加速度
        speed_increase = (self.score // 100) * self.config.SPEED_INCREMENT
        self.current_speed = min(
            self.config.INITIAL_SPEED + speed_increase,
            self.config.MAX_SPEED
        )
    
    def get_score(self):
        """获取当前分数"""
        return self.score
    
    def get_speed(self):
        """获取当前速度"""
        return self.current_speed
    
    def is_game_over(self):
        """检查游戏是否结束"""
        return self.game_over
    
    def set_game_over(self, value=True):
        """设置游戏结束状态"""
        self.game_over = value
    
    def is_paused(self):
        """检查游戏是否暂停"""
        return self.paused
    
    def toggle_pause(self):
        """切换暂停状态"""
        self.paused = not self.paused
    
    def reset(self):
        """重置游戏状态"""
        self.score = 0
        self.current_speed = self.config.INITIAL_SPEED
        self.game_over = False
        self.paused = False
