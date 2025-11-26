import pygame
import sys 
from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event 
from shot import Shot

pygame.init()
pygame.display.set_caption("Asteroids")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# -------------------------------------------------------
# 1️⃣ 创建 groups（必须在 Player 创建前）
# -------------------------------------------------------
updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
shots = pygame.sprite.Group()

# 告诉 Player：未来创建的 Player 实例要加入这些组
Player.containers = (updatable, drawable)
Asteroid.containers = (asteroids, updatable, drawable)
AsteroidField.containers = (updatable,)
Shot.containers = (shots, updatable, drawable)



# -------------------------------------------------------
# 2️⃣ 创建 Player（此时会自动加入两个 group）
# -------------------------------------------------------
player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
asteroid_field = AsteroidField()

# -------------------------------------------------------
# 3️⃣ 游戏循环
# -------------------------------------------------------
clock = pygame.time.Clock()
dt = 0

while True:
    log_state()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # ----- 使用 group 统一更新 -----
    updatable.update(dt)

    # ----- 检查碰撞 -----
    for asteroid in asteroids:
        if player.collides_with(asteroid):
            log_event("player_hit")
            print("Game Over!")
            pygame.quit()
            sys.exit()

    # ----- 检查子弹与陨石碰撞 -----
    for asteroid in asteroids:
        for shot in shots:
            if asteroid.collides_with(shot):
                log_event("asteroid_shot")
                asteroid.kill()
                shot.kill()

    # ----- 使用 group 统一绘制 -----
    screen.fill("black")

    for sprite in drawable:
        sprite.draw(screen)


    pygame.display.flip()

    # 计算 delta time
    dt = clock.tick(60) / 1000
