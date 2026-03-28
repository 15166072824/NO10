from singleton import Singleton

class GameConfig(metaclass=Singleton):
    """游戏配置管理类（单例）"""
    
    # 窗口设置
    WINDOW_WIDTH = 800
    WINDOW_HEIGHT = 600
    GRID_SIZE = 20
    
    # 颜色定义
    COLORS = {
        'WHITE': (255, 255, 255),
        'BLACK': (0, 0, 0),
        'RED': (255, 0, 0),
        'GREEN': (0, 255, 0),
        'BLUE': (0, 0, 255),
        'YELLOW': (255, 255, 0),
        'ORANGE': (255, 165, 0)
    }
    
    # 游戏速度设置
    INITIAL_SPEED = 5
    SPEED_INCREMENT = 0.5
    MAX_SPEED = 20
    
    # 方向定义
    DIRECTIONS = {
        'UP': (0, -1),
        'DOWN': (0, 1),
        'LEFT': (-1, 0),
        'RIGHT': (1, 0)
    }
    
    def get_grid_count(self):
        """获取网格数量"""
        return (self.WINDOW_WIDTH // self.GRID_SIZE, 
                self.WINDOW_HEIGHT // self.GRID_SIZE)
