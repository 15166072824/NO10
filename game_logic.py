import random
import json
import os

# 游戏常量
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 600
PLAYER_SPEED = 5
BULLET_SPEED = 8
ENEMY_SPEED_BASE = 2
ENEMY_SPAWN_INTERVAL = 60  # 帧
SCORE_FILE = "scores.json"

class Player:
    def __init__(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT - 80
        self.width = 50
        self.height = 60
        self.health = 100
        self.speed = PLAYER_SPEED
        self.bullets = []
        self.last_shot = 0
        self.shot_interval = 15  # 射击间隔

    def move(self, dx, dy):
        self.x = max(0, min(SCREEN_WIDTH - self.width, self.x + dx))
        self.y = max(0, min(SCREEN_HEIGHT - self.height, self.y + dy))

    def shoot(self):
        if self.last_shot >= self.shot_interval:
            bullet = Bullet(self.x + self.width // 2, self.y)
            self.bullets.append(bullet)
            self.last_shot = 0

    def update(self):
        self.last_shot += 1
        self.shoot()  # 自动射击
        
        # 更新子弹位置
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.y < 0:
                self.bullets.remove(bullet)

    def get_rect(self):
        return (self.x, self.y, self.width, self.height)

class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 4
        self.height = 15
        self.speed = BULLET_SPEED

    def update(self):
        self.y -= self.speed

    def get_rect(self):
        return (self.x - self.width // 2, self.y, self.width, self.height)

class Enemy:
    def __init__(self):
        self.x = random.randint(0, SCREEN_WIDTH - 40)
        self.y = -50
        self.width = 40
        self.height = 40
        self.speed = ENEMY_SPEED_BASE + random.random() * 2
        self.health = 1
        self.points = 100

    def update(self):
        self.y += self.speed

    def get_rect(self):
        return (self.x, self.y, self.width, self.height)

    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT

class GameLogic:
    def __init__(self):
        self.player = Player()
        self.enemies = []
        self.score = 0
        self.frame_count = 0
        self.game_over = False
        self.paused = False
        self.scores = self.load_scores()

    def update(self, keys):
        if self.game_over or self.paused:
            return

        self.frame_count += 1
        
        # 处理玩家移动
        dx = dy = 0
        if keys.get("left"):
            dx -= self.player.speed
        if keys.get("right"):
            dx += self.player.speed
        if keys.get("up"):
            dy -= self.player.speed
        if keys.get("down"):
            dy += self.player.speed
        self.player.move(dx, dy)
        
        # 更新玩家和子弹
        self.player.update()
        
        # 生成敌人
        if self.frame_count % ENEMY_SPAWN_INTERVAL == 0:
            self.enemies.append(Enemy())
        
        # 更新敌人
        for enemy in self.enemies[:]:
            enemy.update()
            if enemy.is_off_screen():
                self.enemies.remove(enemy)
                self.score -= 50  # 漏掉敌人扣分
        
        # 碰撞检测
        self.check_collisions()
        
        # 检查游戏结束
        if self.player.health <= 0:
            self.game_over = True
            self.save_score()

    def check_collisions(self):
        # 子弹与敌人碰撞
        for bullet in self.player.bullets[:]:
            for enemy in self.enemies[:]:
                if self.rect_collision(bullet.get_rect(), enemy.get_rect()):
                    enemy.health -= 1
                    if enemy.health <= 0:
                        self.score += enemy.points
                        self.enemies.remove(enemy)
                    if bullet in self.player.bullets:
                        self.player.bullets.remove(bullet)
                    break
        
        # 敌人与玩家碰撞
        player_rect = self.player.get_rect()
        for enemy in self.enemies[:]:
            if self.rect_collision(player_rect, enemy.get_rect()):
                self.player.health -= 20
                self.enemies.remove(enemy)

    def rect_collision(self, rect1, rect2):
        x1, y1, w1, h1 = rect1
        x2, y2, w2, h2 = rect2
        return x1 < x2 + w2 and x1 + w1 > x2 and y1 < y2 + h2 and y1 + h1 > y2

    def save_score(self):
        self.scores.append(self.score)
        self.scores.sort(reverse=True)
        self.scores = self.scores[:10]  # 只保存前10名
        with open(SCORE_FILE, 'w') as f:
            json.dump(self.scores, f)

    def load_scores(self):
        if os.path.exists(SCORE_FILE):
            with open(SCORE_FILE, 'r') as f:
                return json.load(f)
        return []

    def restart(self):
        self.__init__()
