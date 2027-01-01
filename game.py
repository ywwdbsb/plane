from sys import exit

import pygame

from consts import BASE
from player import Player


class Game:
    WIDTH = 600
    HEIGHT = 800
    TITLE = "Plane Game"
    BG_COLOR = "#F5CC46"
    BOUND_COLOR = "#86E916"
    FPS = 60

    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((Game.WIDTH, Game.HEIGHT))
        pygame.display.set_caption(Game.TITLE)
        self.screen_rect = self.screen.get_frect()
        self.clock = pygame.time.Clock()
        self.player = Player()
        self.player.rect.midbottom = self.screen_rect.midbottom
        self.players = pygame.sprite.GroupSingle(self.player)
        self.font = pygame.font.Font(BASE / "fonts/Minecraft-Unifont.ttf", 30)
        self.paused_text = self.font.render("Press space to continue", True, "#000000")
        self.paused_surf = pygame.Surface(
            (Game.WIDTH, Game.HEIGHT), flags=pygame.SRCALPHA
        )
        self.paused_surf.fill("#7272727D")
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
        self.screen.fill(Game.BG_COLOR)
        self.player.bullets.draw(self.screen)
        self.players.draw(self.screen)
        if not self.active:
            self.screen.blit(self.paused_surf, special_flags=pygame.BLEND_RGBA_MULT)
            paused_text_rect = self.paused_text.get_frect(
                center=(Game.WIDTH // 2, Game.HEIGHT // 2)
            )
            self.screen.blit(self.paused_text, paused_text_rect)
        pygame.display.update()

    def update(self):
        if self.active:
            self.players.update(bounds=self.screen_rect, now=self.time)
            self.player.bullets.update(bounds=self.screen_rect)

    def mainloop(self):
        while True:
            self.deal_events()
            self.update()
            self.display()
            dt = self.clock.tick(Game.FPS)
            if self.active:
                self.time += dt
