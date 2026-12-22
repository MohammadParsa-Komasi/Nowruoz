import pygame
import os

from settings import *
from player.player import Player
from systems.collision import CollisionSystem


class GameScene:

    def __init__(self, screen):
        self.screen = screen

        root = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        background_path = os.path.join(
            root,
            BACKGROUND_PATH
        )

        self.background = pygame.image.load(
            background_path
        ).convert()

        self.background = pygame.transform.smoothscale(
            self.background,
            (WORLD_WIDTH, WORLD_HEIGHT)
        )

        self.collision_system = CollisionSystem()

        self.create_obstacles()

        self.player = Player(
            1280,
            720,
            self.collision_system
        )

        self.camera_x = 0
        self.camera_y = 0

    def create_obstacles(self):

        self.collision_system.add_obstacle(
            0, 900, WORLD_WIDTH, 120
        )

        houses = [
            (300, 250, 220, 180),
            (650, 220, 220, 180),
            (1600, 250, 220, 180),
            (2000, 300, 220, 180)
        ]

        trees = [
            (150, 150),
            (450, 650),
            (900, 250),
            (1800, 700),
            (2200, 200)
        ]

        for x, y, width, height in houses:
            self.collision_system.add_obstacle(
                x, y, width, height
            )

        for x, y in trees:
            self.collision_system.add_obstacle(
                x, y, 70, 70
            )

    def handle_event(self, event):
        pass

    def update(self, dt):

        self.player.update(dt)

        self.camera_x = (
            self.player.rect.centerx - SCREEN_WIDTH // 2
        )

        self.camera_y = (
            self.player.rect.centery - SCREEN_HEIGHT // 2
        )

        self.camera_x = max(
            0,
            min(
                self.camera_x,
                WORLD_WIDTH - SCREEN_WIDTH
            )
        )

        self.camera_y = max(
            0,
            min(
                self.camera_y,
                WORLD_HEIGHT - SCREEN_HEIGHT
            )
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
