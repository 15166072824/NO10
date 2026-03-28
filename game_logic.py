import random
import json
import os

class Player:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = 5
        self.health = 3

    def move(self, dx, dy, screen_width, screen_height):
        new_x = self.x + dx * self.speed
        new_y = self.y + dy * self.speed
        if 0 <= new_x <= screen_width - self.width:
            self.x = new_x
        if 0 <= new_y <= screen_height - self.height:
            self.y = new_y

class Enemy:
    def __init__(self, x, y, width, height, speed):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed

    def update(self):
        self.y += self.speed

class Bullet:
    def __init__(self, x, y, width, height, speed):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed

    def update(self):
        self.y -= self.speed

class GameLogic:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.player = Player(screen_width // 2 - 25, screen_height - 80, 50, 50)
        self.enemies = []
        self.bullets = []
        self.score = 0
        self.game_over = False
        self.enemy_spawn_timer = 0
        self.enemy_spawn_interval = 60
        self.shoot_timer = 0
        self.shoot_interval = 15
        self.leaderboard_file = "leaderboard.json"
        self.leaderboard = self.load_leaderboard()

    def spawn_enemy(self):
        enemy_width = 40
        enemy_height = 40
        x = random.randint(0, self.screen_width - enemy_width)
        speed = random.uniform(2, 5)
        self.enemies.append(Enemy(x, -enemy_height, enemy_width, enemy_height, speed))

    def shoot(self):
        bullet_width = 8
        bullet_height = 16
        x = self.player.x + self.player.width // 2 - bullet_width // 2
        y = self.player.y
        self.bullets.append(Bullet(x, y, bullet_width, bullet_height, 10))

    def check_collision(self, rect1, rect2):
        return (rect1.x < rect2.x + rect2.width and
                rect1.x + rect1.width > rect2.x and
                rect1.y < rect2.y + rect2.height and
                rect1.y + rect1.height > rect2.y)

    def update(self, keys):
        if self.game_over:
            return

        dx = 0
        dy = 0
        if keys.get('left'):
            dx = -1
        if keys.get('right'):
            dx = 1
        if keys.get('up'):
            dy = -1
        if keys.get('down'):
            dy = 1
        self.player.move(dx, dy, self.screen_width, self.screen_height)

        self.shoot_timer += 1
        if self.shoot_timer >= self.shoot_interval:
            self.shoot()
            self.shoot_timer = 0

        self.enemy_spawn_timer += 1
        if self.enemy_spawn_timer >= self.enemy_spawn_interval:
            self.spawn_enemy()
            self.enemy_spawn_timer = 0

        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.y < -bullet.height:
                self.bullets.remove(bullet)

        for enemy in self.enemies[:]:
            enemy.update()
            if enemy.y > self.screen_height:
                self.enemies.remove(enemy)

        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                if self.check_collision(bullet, enemy):
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    if enemy in self.enemies:
                        self.enemies.remove(enemy)
                    self.score += 10

        for enemy in self.enemies[:]:
            if self.check_collision(self.player, enemy):
                self.player.health -= 1
                self.enemies.remove(enemy)
                if self.player.health <= 0:
                    self.game_over = True
                    self.save_score()

    def load_leaderboard(self):
        if os.path.exists(self.leaderboard_file):
            try:
                with open(self.leaderboard_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_score(self):
        self.leaderboard.append(self.score)
        self.leaderboard.sort(reverse=True)
        self.leaderboard = self.leaderboard[:10]
        try:
            with open(self.leaderboard_file, 'w') as f:
                json.dump(self.leaderboard, f)
        except:
            pass

    def reset(self):
        self.player = Player(self.screen_width // 2 - 25, self.screen_height - 80, 50, 50)
        self.enemies = []
        self.bullets = []
        self.score = 0
        self.game_over = False
        self.enemy_spawn_timer = 0
        self.shoot_timer = 0
