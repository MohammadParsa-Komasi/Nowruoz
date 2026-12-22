import pygame
import os

from settings import *
from player.player import Player
from systems.collision import CollisionSystem


class GameScene:

    def __init__(self, screen):

        self.screen = screen

        root = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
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

        self.collision_system = CollisionSystem(
            WORLD_WIDTH,
            WORLD_HEIGHT
        )

        self.create_obstacles()

        self.player = Player(
            WORLD_WIDTH // 2,
            WORLD_HEIGHT // 2
        )

        self.camera_x = 0
        self.camera_y = 0

        self.debug_mode = False

    def create_obstacles(self):

        houses = [

            (225, 193, 157, 138),
            (454, 173, 129, 111),
            (947, 165, 143, 125),
            (1154, 228, 157, 138),
            (239, 455, 129, 113),
            (1125, 449, 142, 123),
            (418, 739, 129, 111),
            (982, 732, 144, 123)

        ]

        for obstacle in houses:

            self.collision_system.add_obstacle(
                *obstacle
            )

        trees = [

            (90, 155, 75, 75),
            (375, 85, 75, 75),
            (565, 135, 55, 55),
            (875, 85, 75, 75),
            (1095, 85, 75, 75),
            (1340, 155, 75, 75),
            (175, 345, 65, 65),
            (1375, 365, 75, 75),
            (90, 550, 75, 75),
            (1345, 625, 65, 65),
            (205, 735, 75, 75),
            (635, 795, 75, 65),
            (875, 795, 75, 65),
            (1240, 765, 75, 75)

        ]

        for obstacle in trees:

            self.collision_system.add_obstacle(
                *obstacle
            )

        river_y = 640
        river_height = 57

        bridge_start = 693
        bridge_end = 850

        self.collision_system.add_obstacle(
            53,
            river_y,
            bridge_start - 53,
            river_height
        )

        self.collision_system.add_obstacle(
            bridge_end,
            river_y,
            1484 - bridge_end,
            river_height
        )

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_F3:

                self.debug_mode = not self.debug_mode

    def update(self, dt):

        self.player.update(
            dt,
            self.collision_system
        )

        self.camera_x = (
            self.player.rect.centerx -
            SCREEN_WIDTH // 2
        )

        self.camera_y = (
            self.player.rect.centery -
            SCREEN_HEIGHT // 2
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

        if self.debug_mode:

            self.collision_system.draw_debug(
                self.screen,
                self.camera_x,
                self.camera_y
            )
