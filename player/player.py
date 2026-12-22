import pygame
import os

from settings import *


class Player:

    def __init__(self, x, y, collision_system):
        self.x = float(x)
        self.y = float(y)

        self.width = 42
        self.height = 58

        self.speed = PLAYER_SPEED

        self.rect = pygame.Rect(
            x,
            y,
            self.width,
            self.height
        )

        self.collision_system = collision_system

        root = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        image_path = os.path.join(root, PLAYER_PATH)

        self.image = None

        if os.path.exists(image_path):
            self.image = pygame.image.load(
                image_path
            ).convert_alpha()

            self.image = pygame.transform.smoothscale(
                self.image,
                PLAYER_SIZE
            )

    def move_axis(self, amount, axis):
        if axis == "x":
            self.x += amount
        else:
            self.y += amount

        self.rect.topleft = (
            round(self.x),
            round(self.y)
        )

        if self.collision_system.check_collision(self.rect):
            if axis == "x":
                self.x -= amount
            else:
                self.y -= amount

            self.rect.topleft = (
                round(self.x),
                round(self.y)
            )

    def update(self, dt):
        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= 1

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += 1

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1

        if dx != 0 or dy != 0:
            direction = pygame.Vector2(dx, dy).normalize()

            self.move_axis(
                direction.x * self.speed * dt,
                "x"
            )

            self.move_axis(
                direction.y * self.speed * dt,
                "y"
            )

        self.x = max(
            0,
            min(self.x, WORLD_WIDTH - self.width)
        )

        self.y = max(
            0,
            min(self.y, WORLD_HEIGHT - self.height)
        )

        self.rect.topleft = (
            round(self.x),
            round(self.y)
        )

    def draw(self, screen, camera_x, camera_y):
        screen_x = self.rect.centerx - camera_x
        screen_y = self.rect.bottom - camera_y

        if self.image:
            image_rect = self.image.get_rect(
                midbottom=(screen_x, screen_y + 5)
            )

            pygame.draw.ellipse(
                screen,
                (45, 55, 40),
                (screen_x - 24, screen_y - 10, 48, 13)
            )

            screen.blit(
                self.image,
                image_rect
            )

        else:
            pygame.draw.rect(
                screen,
                (40, 120, 190),
                (
                    screen_x - self.width // 2,
                    screen_y - self.height,
                    self.width,
                    self.height
                )
            )
