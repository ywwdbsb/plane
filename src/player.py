from math import cos, radians, sin, sqrt

import pygame

from bullet import Bullet
from consts import BASE


class Player(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()
        image_path = BASE / "images/Ships/ship_0000.png"
        image = pygame.image.load(image_path).convert_alpha()
        # 用于旋转 直接用 self.image 会爆炸
        self.original_image: pygame.Surface = pygame.transform.scale_by(image, 3)
        self.image: pygame.Surface = self.original_image
        self.rect: pygame.FRect = self.image.get_frect()
        self.angle = 0
        self.rotation_speed = 3
        self.speed = 5
        self.bullets = pygame.sprite.Group()
        self.shoot_cooldown = 200  # (ms)
        self.last_shoot = 0  # 上次发射的时间 (ms)

    def update(self, bounds: pygame.FRect, now: int):
        keys = pygame.key.get_pressed()
        self.move(keys, bounds)
        self.rotate(keys)
        self.shoot(keys, now)

    def rotate(self, keys: pygame.key.ScancodeWrapper):
        da = (keys[pygame.K_a] - keys[pygame.K_d]) * self.rotation_speed
        if da == 0:
            return
        self.angle = (self.angle + da) % 360
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_frect(center=self.rect.center)

    def move(self, keys: pygame.key.ScancodeWrapper, bounds: pygame.FRect):
        dx = keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
        dy = keys[pygame.K_DOWN] - keys[pygame.K_UP]
        speed = self.speed
        if dx and dy:
            speed /= sqrt(2)
        right_angle = (self.angle + 90) % 360
        self.rect.x += dx * speed * sin(radians(right_angle))
        self.rect.y += dx * speed * cos(radians(right_angle))
        self.rect.x += dy * speed * sin(radians(self.angle))
        self.rect.y += dy * speed * cos(radians(self.angle))
        self.rect.clamp_ip(bounds)

    def shoot(self, keys: pygame.key.ScancodeWrapper, now: int):
        if not (keys[pygame.K_s] and now - self.last_shoot >= self.shoot_cooldown):
            return
        bullet = Bullet(self.rect.center, self.angle)
        self.bullets.add(bullet)
        self.last_shoot = now
