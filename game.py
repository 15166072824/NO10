import pygame
import sys
from snake import Snake
from food import Food
from game_state import GameState
from renderer import Renderer
from config import GameConfig

class Game:
    """游戏主类，控制游戏逻辑和流程"""
    
    def __init__(self):
        self.config = GameConfig()
        self.game_state = GameState()
        self.renderer = Renderer()
        self.snake = None
        self.food = None
        self._init_game()
    
    def _init_game(self):
        """初始化游戏对象"""
        grid_width, grid_height = self.config.get_grid_count()
        # 在屏幕中央创建蛇
        start_x = grid_width // 2
        start_y = grid_height // 2
        self.snake = Snake(start_x, start_y)
        self.food = Food()
        self.food.generate_new(self.snake.get_body())
    
    def _handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit()
            
            if event.type == pygame.KEYDOWN:
                # 游戏结束时的处理
                if self.game_state.is_game_over():
                    if event.key == pygame.K_r:
                        self._restart()
                    elif event.key == pygame.K_q:
                        self._quit()
                else:
                    # 方向控制
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.set_direction(self.config.DIRECTIONS['UP'])
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.set_direction(self.config.DIRECTIONS['DOWN'])
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.set_direction(self.config.DIRECTIONS['LEFT'])
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.set_direction(self.config.DIRECTIONS['RIGHT'])
                    # 暂停控制
                    elif event.key == pygame.K_p:
                        self.game_state.toggle_pause()
    
    def _update_game_logic(self):
        """更新游戏逻辑"""
        if self.game_state.is_paused() or self.game_state.is_game_over():
            return
        
        # 移动蛇
        self.snake.move()
        
        # 检测是否吃到食物
        if self.snake.get_head() == self.food.get_position():
            self.snake.grow()
            self.game_state.add_score()
            self.food.generate_new(self.snake.get_body())
        
        # 检测碰撞
        if self.snake.check_collision():
            self.game_state.set_game_over()
    
    def _render(self):
        """渲染游戏画面"""
        self.renderer.clear_screen()
        
        # 绘制蛇和食物
        self.renderer.draw_snake(self.snake.get_body())
        self.renderer.draw_food(self.food.get_position())
        
        # 绘制分数和速度
        self.renderer.draw_score(
            self.game_state.get_score(),
            self.game_state.get_speed()
        )
        
        # 绘制暂停界面
        if self.game_state.is_paused():
            self.renderer.draw_pause()
        
        # 绘制游戏结束界面
        if self.game_state.is_game_over():
            self.renderer.draw_game_over()
        
        self.renderer.update_display()
    
    def _restart(self):
        """重新开始游戏"""
        self.game_state.reset()
        self._init_game()
    
    def _quit(self):
        """退出游戏"""
        self.renderer.quit()
        sys.exit()
    
    def run(self):
        """运行游戏主循环"""
        while True:
            self._handle_events()
            self._update_game_logic()
            self._render()
            self.renderer.tick(self.game_state.get_speed())

if __name__ == "__main__":
    game = Game()
    game.run()
