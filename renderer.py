import pygame
from singleton import Singleton
from config import GameConfig

class Renderer(metaclass=Singleton):
    """游戏渲染类（单例）"""
    
    def __init__(self):
        self.config = GameConfig()
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        )
        pygame.display.set_caption("贪吃蛇游戏")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
    
    def clear_screen(self):
        """清空屏幕"""
        self.screen.fill(self.config.COLORS['BLACK'])
    
    def draw_snake(self, snake_body):
        """绘制蛇"""
        grid_size = self.config.GRID_SIZE
        # 绘制蛇头
        head_x, head_y = snake_body[0]
        pygame.draw.rect(
            self.screen,
            self.config.COLORS['ORANGE'],
            (head_x * grid_size, head_y * grid_size, grid_size - 1, grid_size - 1)
        )
        # 绘制蛇身
        for x, y in snake_body[1:]:
            pygame.draw.rect(
                self.screen,
                self.config.COLORS['GREEN'],
                (x * grid_size, y * grid_size, grid_size - 1, grid_size - 1)
            )
    
    def draw_food(self, food_position):
        """绘制食物"""
        grid_size = self.config.GRID_SIZE
        x, y = food_position
        pygame.draw.circle(
            self.screen,
            self.config.COLORS['RED'],
            (x * grid_size + grid_size // 2, y * grid_size + grid_size // 2),
            grid_size // 2 - 1
        )
    
    def draw_score(self, score, speed):
        """绘制分数和速度信息"""
        # 绘制分数
        score_text = self.font.render(f"分数: {score}", True, self.config.COLORS['WHITE'])
        self.screen.blit(score_text, (10, 10))
        
        # 绘制速度
        speed_text = self.small_font.render(f"速度: {speed:.1f}", True, self.config.COLORS['YELLOW'])
        self.screen.blit(speed_text, (10, 50))
    
    def draw_game_over(self):
        """绘制游戏结束界面"""
        text1 = self.font.render("游戏结束!", True, self.config.COLORS['RED'])
        text2 = self.small_font.render("按 R 重新开始", True, self.config.COLORS['WHITE'])
        text3 = self.small_font.render("按 Q 退出游戏", True, self.config.COLORS['WHITE'])
        
        # 居中显示
        text1_rect = text1.get_rect(center=(self.config.WINDOW_WIDTH // 2, self.config.WINDOW_HEIGHT // 2 - 50))
        text2_rect = text2.get_rect(center=(self.config.WINDOW_WIDTH // 2, self.config.WINDOW_HEIGHT // 2))
        text3_rect = text3.get_rect(center=(self.config.WINDOW_WIDTH // 2, self.config.WINDOW_HEIGHT // 2 + 30))
        
        self.screen.blit(text1, text1_rect)
        self.screen.blit(text2, text2_rect)
        self.screen.blit(text3, text3_rect)
    
    def draw_pause(self):
        """绘制暂停界面"""
        text = self.font.render("暂停 - 按 P 继续", True, self.config.COLORS['BLUE'])
        text_rect = text.get_rect(center=(self.config.WINDOW_WIDTH // 2, self.config.WINDOW_HEIGHT // 2))
        self.screen.blit(text, text_rect)
    
    def update_display(self):
        """更新显示"""
        pygame.display.flip()
    
    def tick(self, fps):
        """控制帧率"""
        self.clock.tick(fps)
    
    def quit(self):
        """退出游戏"""
        pygame.quit()
