import pygame

from player.player import Player


class GameScene:

    def __init__(self, screen):

        self.screen = screen

        self.player = Player(600, 350)

    def handle_event(self, event):

        pass

    def update(self, dt):

        self.player.update(dt)

    def draw(self):

        self.screen.fill((105, 165, 100))

        pygame.draw.rect(
            self.screen,
            (190, 160, 115),
            (0, 300, 1280, 140)
        )

        pygame.draw.rect(
            self.screen,
            (70, 130, 75),
            (0, 0, 1280, 300)
        )

        self.player.draw(self.screen)
