from config import GameConfig

class Snake:
    """蛇类，管理蛇的状态和行为"""
    
    def __init__(self, start_x, start_y, length=3):
        self.config = GameConfig()
        self.body = [(start_x - i, start_y) for i in range(length)]
        self.direction = self.config.DIRECTIONS['RIGHT']
        self.next_direction = self.direction
        self.grow_pending = False
        
    def get_head(self):
        """获取蛇头坐标"""
        return self.body[0]
    
    def set_direction(self, new_direction):
        """设置下一个移动方向（防止180度掉头）"""
        dx, dy = new_direction
        current_dx, current_dy = self.direction
        
        # 防止直接反向移动
        if (dx, dy) != (-current_dx, -current_dy):
            self.next_direction = new_direction
    
    def move(self):
        """移动蛇"""
        # 更新方向
        self.direction = self.next_direction
        dx, dy = self.direction
        
        # 计算新的头部位置
        head_x, head_y = self.get_head()
        new_head = (head_x + dx, head_y + dy)
        
        # 添加新头部
        self.body.insert(0, new_head)
        
        # 如果不需要增长，移除尾部
        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False
    
    def grow(self):
        """标记下一次移动需要增长"""
        self.grow_pending = True
    
    def check_collision(self):
        """检测碰撞（撞墙或撞到自己）"""
        head_x, head_y = self.get_head()
        grid_width, grid_height = self.config.get_grid_count()
        
        # 撞墙检测
        if (head_x < 0 or head_x >= grid_width or
            head_y < 0 or head_y >= grid_height):
            return True
        
        # 撞到自己检测
        if (head_x, head_y) in self.body[1:]:
            return True
        
        return False
    
    def get_body(self):
        """获取蛇的身体坐标列表"""
        return self.body
