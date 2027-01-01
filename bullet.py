from math import cos, radians, sin

import pygame

from consts import BASE


class Bullet(pygame.sprite.Sprite):
    IMAGE: pygame.Surface | None = None

    def __init__(self, pos: tuple[float, float], angle: float) -> None:
        super().__init__()
        if Bullet.IMAGE is None:
            Bullet.IMAGE = pygame.image.load(
                BASE / "images/Tiles/tile_0000.png"
            ).convert_alpha()
        self.image = pygame.transform.rotozoom(Bullet.IMAGE, angle, 3)
        self.rect: pygame.FRect = self.image.get_frect(center=pos)
        self.speed = 15
        self.dx = -self.speed * sin(radians(angle))
        self.dy = -self.speed * cos(radians(angle))

    def update(self, bounds: pygame.FRect) -> None:
        self.rect.x += self.dx
        self.rect.y += self.dy
        if not bounds.colliderect(self.rect):
            self.kill()
