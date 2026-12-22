import pygame
import os

from player.player import Player


class GameScene:

    def __init__(self, screen):
        self.screen = screen

        self.background_path = os.path.join(
            os.path.dirname(__file__),
            "..",
            "assets",
            "images",
            "environment",
            "village_background.png"
        )

        self.background_path = os.path.abspath(
            self.background_path
        )

        self.background = pygame.image.load(
            self.background_path
        ).convert()

        self.player = Player(1280, 720)

        self.camera_x = 0
        self.camera_y = 0

    def handle_event(self, event):
        pass

    def update(self, dt):
        self.player.update(dt)

        self.camera_x = self.player.rect.centerx - 640
        self.camera_y = self.player.rect.centery - 360

        self.camera_x = max(
            0,
            min(self.camera_x, 2560 - 1280)
        )

        self.camera_y = max(
            0,
            min(self.camera_y, 1440 - 720)
        )

    def draw(self):
        self.screen.blit(
            self.background,
            (-self.camera_x, -self.camera_y)
        )

        self.player.draw(
            self.screen,
            self.camera_x,
            self.camera_y
        )
