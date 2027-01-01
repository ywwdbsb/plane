from sys import exit

import pygame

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
        self.screen_rect = self.screen.get_frect()
        self.clock = pygame.time.Clock()
        self.player = Player()
        self.player.rect.midbottom = self.screen_rect.midbottom
        self.players = pygame.sprite.GroupSingle(self.player)
        pygame.display.set_caption(Game.TITLE)

    @staticmethod
    def deal_events():
        events = pygame.event.get()
        for ev in events:
            match ev.type:
                case pygame.QUIT:
                    pygame.quit()
                    exit()

    def display(self):
        self.screen.fill(Game.BG_COLOR)
        self.player.bullets.draw(self.screen)
        self.players.draw(self.screen)
        pygame.display.update()

    def update(self):
        self.players.update(bounds=self.screen_rect)
        self.player.bullets.update(bounds=self.screen_rect)

    def mainloop(self):
        while True:
            self.deal_events()
            self.update()
            self.display()
            self.clock.tick(Game.FPS)
