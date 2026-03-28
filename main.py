import pygame
import sys
from game_logic import GameLogic, SCREEN_WIDTH, SCREEN_HEIGHT

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

class GameUI:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("竖版打飞机")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.game = GameLogic()
        self.keys = {"left": False, "right": False, "up": False, "down": False}
        self.show_leaderboard = False

    def draw_player(self):
        # 绘制飞机
        x, y = self.game.player.x, self.game.player.y
        points = [
            (x + 25, y),
            (x + 50, y + 60),
            (x + 25, y + 50),
            (x, y + 60)
        ]
        pygame.draw.polygon(self.screen, GREEN, points)
        # 绘制飞机尾焰
        pygame.draw.polygon(self.screen, YELLOW, [
            (x + 20, y + 55),
            (x + 25, y + 70),
            (x + 30, y + 55)
        ])

    def draw_bullets(self):
        for bullet in self.game.player.bullets:
            pygame.draw.rect(self.screen, YELLOW, 
                           (bullet.x - 2, bullet.y, 4, 15))

    def draw_enemies(self):
        for enemy in self.game.enemies:
            # 绘制敌人
            pygame.draw.rect(self.screen, RED, 
                           (enemy.x, enemy.y, enemy.width, enemy.height))
            # 绘制敌人眼睛
            pygame.draw.circle(self.screen, WHITE, 
                             (enemy.x + 15, enemy.y + 15), 5)
            pygame.draw.circle(self.screen, WHITE, 
                             (enemy.x + 25, enemy.y + 15), 5)
            pygame.draw.circle(self.screen, BLACK, 
                             (enemy.x + 15, enemy.y + 15), 2)
            pygame.draw.circle(self.screen, BLACK, 
                             (enemy.x + 25, enemy.y + 15), 2)

    def draw_score(self):
        score_text = self.font.render(f"分数: {self.game.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

    def draw_health(self):
        health_text = self.font.render(f"生命: {self.game.player.health}", 
                                     True, GREEN if self.game.player.health > 50 else RED)
        self.screen.blit(health_text, (10, 50))

    def draw_leaderboard(self):
        leaderboard_text = self.font.render("排行榜", True, WHITE)
        self.screen.blit(leaderboard_text, (SCREEN_WIDTH // 2 - 50, 150))
        
        for i, score in enumerate(self.game.scores[:10]):
            score_entry = self.small_font.render(f"{i+1}. {score}", True, WHITE)
            self.screen.blit(score_entry, (SCREEN_WIDTH // 2 - 30, 200 + i * 30))

    def draw_game_over(self):
        game_over_text = self.font.render("游戏结束!", True, RED)
        self.screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 60, SCREEN_HEIGHT // 2 - 50))
        
        final_score = self.font.render(f"最终分数: {self.game.score}", True, WHITE)
        self.screen.blit(final_score, (SCREEN_WIDTH // 2 - 70, SCREEN_HEIGHT // 2))
        
        restart_text = self.small_font.render("按R键重新开始", True, WHITE)
        self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - 60, SCREEN_HEIGHT // 2 + 50))
        
        leaderboard_text = self.small_font.render("按L键查看排行榜", True, WHITE)
        self.screen.blit(leaderboard_text, (SCREEN_WIDTH // 2 - 70, SCREEN_HEIGHT // 2 + 80))

    def draw_pause(self):
        pause_text = self.font.render("暂停", True, WHITE)
        self.screen.blit(pause_text, (SCREEN_WIDTH // 2 - 30, SCREEN_HEIGHT // 2))

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.keys["left"] = True
                if event.key == pygame.K_RIGHT:
                    self.keys["right"] = True
                if event.key == pygame.K_UP:
                    self.keys["up"] = True
                if event.key == pygame.K_DOWN:
                    self.keys["down"] = True
                if event.key == pygame.K_p:
                    self.game.paused = not self.game.paused
                if event.key == pygame.K_r and self.game.game_over:
                    self.game.restart()
                    self.show_leaderboard = False
                if event.key == pygame.K_l and self.game.game_over:
                    self.show_leaderboard = not self.show_leaderboard
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.keys["left"] = False
                if event.key == pygame.K_RIGHT:
                    self.keys["right"] = False
                if event.key == pygame.K_UP:
                    self.keys["up"] = False
                if event.key == pygame.K_DOWN:
                    self.keys["down"] = False

    def run(self):
        while True:
            self.handle_events()
            
            self.game.update(self.keys)
            
            self.screen.fill(BLACK)
            
            if self.game.game_over:
                if self.show_leaderboard:
                    self.draw_leaderboard()
                else:
                    self.draw_game_over()
            else:
                if self.game.paused:
                    self.draw_pause()
                else:
                    self.draw_enemies()
                    self.draw_bullets()
                    self.draw_player()
                    self.draw_score()
                    self.draw_health()
            
            pygame.display.flip()
            self.clock.tick(60)

if __name__ == "__main__":
    game_ui = GameUI()
    game_ui.run()
