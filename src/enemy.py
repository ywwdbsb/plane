from random import randint

import pygame

from consts import BASE, HEIGHT, WIDTH


class Enemy(pygame.sprite.Sprite):
    def __init__(self, *groups) -> None:
        super().__init__(*groups)
        image = pygame.image.load(BASE / "images/Ships/ship_0001.png").convert_alpha()
        self.image = pygame.transform.scale_by(image, 3)
        self.rect: pygame.FRect = self.image.get_frect(midbottom=(randint(0, WIDTH), 0))
        self.speed = 5

    def update(self) -> None:
        self.rect.y += self.speed
        if self.rect.y >= HEIGHT:
            self.kill()
