from sys import exit

import pygame

from consts import *
from enemy import Enemy
from player import Player


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.screen_rect = self.screen.get_frect()
        self.clock = pygame.time.Clock()
        self.players = pygame.sprite.GroupSingle()
        self.player = Player(self.players)
        self.enemies = pygame.sprite.Group()
        self.font = pygame.font.Font(BASE / "fonts/Minecraft-Unifont.ttf", 30)
        self.paused_text = self.font.render("Press space to continue", True, "#000000")
        self.paused_text_rect = self.paused_text.get_frect(
            center=(WIDTH // 2, HEIGHT // 2)
        )
        self.paused_surf = pygame.Surface((WIDTH, HEIGHT), flags=pygame.SRCALPHA)
        self.paused_surf.fill("#7272727D")
        self.last_appear = 0
        self.appear_cooldown = 1000  # (ms)
        self.active = True
        self.time = 0

    def deal_events(self):
        events = pygame.event.get()
        for ev in events:
            match ev.type:
                case pygame.QUIT:
                    pygame.quit()
                    exit()

        keys = pygame.key.get_just_pressed()
        if keys[pygame.K_SPACE]:
            self.active = not self.active

    def display(self):
        self.screen.fill(BG_COLOR)
        self.player.bullets.draw(self.screen)
        self.players.draw(self.screen)
        self.enemies.draw(self.screen)
        if not self.active:
            self.screen.blit(self.paused_surf, special_flags=pygame.BLEND_RGBA_MULT)
            self.screen.blit(self.paused_text, self.paused_text_rect)
        pygame.display.update()

    def update(self):
        if self.active:
            self.players.update(bounds=self.screen_rect, now=self.time)
            self.player.bullets.update(bounds=self.screen_rect)
            self.enemies.update()
            if self.time - self.last_appear >= self.appear_cooldown:
                Enemy(self.enemies)
                self.last_appear = self.time
            if pygame.sprite.spritecollide(self.player, self.enemies, dokill=False):
                pygame.quit()
                exit()
            pygame.sprite.groupcollide(
                self.player.bullets,
                self.enemies,
                dokilla=True,
                dokillb=True,
            )

    def mainloop(self):
        while True:
            self.deal_events()
            self.update()
            self.display()
            dt = self.clock.tick(FPS)
            if self.active:
                self.time += dt
