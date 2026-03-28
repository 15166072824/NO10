import pygame
import sys
from game_logic import GameLogic

class GameUI:
    def __init__(self):
        pygame.init()
        self.screen_width = 480
        self.screen_height = 700
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("竖版打飞机")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)
        self.game_logic = GameLogic(self.screen_width, self.screen_height)
        self.colors = {
            'white': (255, 255, 255),
            'black': (0, 0, 0),
            'red': (255, 0, 0),
            'blue': (0, 0, 255),
            'green': (0, 255, 0),
            'yellow': (255, 255, 0),
            'gray': (128, 128, 128)
        }

    def draw_player(self):
        player = self.game_logic.player
        pygame.draw.rect(self.screen, self.colors['blue'], 
                        (player.x, player.y, player.width, player.height))
        pygame.draw.polygon(self.screen, self.colors['light_blue'] if hasattr(self.colors, 'light_blue') else (100, 200, 255),
                          [(player.x + player.width // 2, player.y),
                           (player.x, player.y + player.height),
                           (player.x + player.width, player.y + player.height)])

    def draw_enemies(self):
        for enemy in self.game_logic.enemies:
            pygame.draw.rect(self.screen, self.colors['red'],
                           (enemy.x, enemy.y, enemy.width, enemy.height))
            pygame.draw.polygon(self.screen, self.colors['dark_red'] if hasattr(self.colors, 'dark_red') else (200, 0, 0),
                              [(enemy.x + enemy.width // 2, enemy.y + enemy.height),
                               (enemy.x, enemy.y),
                               (enemy.x + enemy.width, enemy.y)])

    def draw_bullets(self):
        for bullet in self.game_logic.bullets:
            pygame.draw.rect(self.screen, self.colors['yellow'],
                           (bullet.x, bullet.y, bullet.width, bullet.height))

    def draw_hud(self):
        score_text = self.font.render(f"分数: {self.game_logic.score}", True, self.colors['white'])
        self.screen.blit(score_text, (10, 10))
        
        health_text = self.font.render(f"生命: {self.game_logic.player.health}", True, self.colors['white'])
        self.screen.blit(health_text, (10, 50))

    def draw_game_over(self):
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(128)
        overlay.fill(self.colors['black'])
        self.screen.blit(overlay, (0, 0))

        game_over_text = self.large_font.render("游戏结束", True, self.colors['red'])
        score_text = self.font.render(f"最终分数: {self.game_logic.score}", True, self.colors['white'])
        restart_text = self.font.render("按 R 键重新开始", True, self.colors['white'])
        quit_text = self.font.render("按 Q 键退出", True, self.colors['white'])

        self.screen.blit(game_over_text, 
                        (self.screen_width // 2 - game_over_text.get_width() // 2, 200))
        self.screen.blit(score_text, 
                        (self.screen_width // 2 - score_text.get_width() // 2, 300))
        self.screen.blit(restart_text, 
                        (self.screen_width // 2 - restart_text.get_width() // 2, 400))
        self.screen.blit(quit_text, 
                        (self.screen_width // 2 - quit_text.get_width() // 2, 450))

        self.draw_leaderboard()

    def draw_leaderboard(self):
        leaderboard_title = self.font.render("排行榜:", True, self.colors['white'])
        self.screen.blit(leaderboard_title, 
                        (self.screen_width // 2 - leaderboard_title.get_width() // 2, 520))
        
        for i, score in enumerate(self.game_logic.leaderboard[:5]):
            rank_text = self.font.render(f"{i+1}. {score}", True, self.colors['yellow'])
            self.screen.blit(rank_text, 
                            (self.screen_width // 2 - rank_text.get_width() // 2, 560 + i * 35))

    def get_keys(self):
        keys = pygame.key.get_pressed()
        return {
            'left': keys[pygame.K_LEFT] or keys[pygame.K_a],
            'right': keys[pygame.K_RIGHT] or keys[pygame.K_d],
            'up': keys[pygame.K_UP] or keys[pygame.K_w],
            'down': keys[pygame.K_DOWN] or keys[pygame.K_s]
        }

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if self.game_logic.game_over:
                        if event.key == pygame.K_r:
                            self.game_logic.reset()
                        elif event.key == pygame.K_q:
                            pygame.quit()
                            sys.exit()

            keys = self.get_keys()
            self.game_logic.update(keys)

            self.screen.fill(self.colors['black'])
            
            self.draw_player()
            self.draw_enemies()
            self.draw_bullets()
            self.draw_hud()

            if self.game_logic.game_over:
                self.draw_game_over()

            pygame.display.flip()
            self.clock.tick(60)

if __name__ == "__main__":
    game = GameUI()
    game.run()
