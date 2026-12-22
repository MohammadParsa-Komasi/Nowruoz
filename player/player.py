import pygame
import os

from settings import *


class Player:

    def __init__(self, x, y):

        self.x = float(x)
        self.y = float(y)

        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT

        self.speed = PLAYER_SPEED

        self.rect = pygame.Rect(
            x,
            y,
            self.width,
            self.height
        )

        root = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        image_path = os.path.join(root, PLAYER_PATH)

        if os.path.exists(image_path):

            self.image = pygame.image.load(
                image_path
            ).convert_alpha()

            self.image = pygame.transform.smoothscale(
                self.image,
                PLAYER_IMAGE_SIZE
            )

        else:

            self.image = None

    def update(self, dt, collision_system):

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy = -1

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy = 1

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx = -1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx = 1

        if dx != 0 and dy != 0:

            direction = pygame.Vector2(
                dx,
                dy
            ).normalize()

            dx = direction.x
            dy = direction.y

        self.move_x(dx * self.speed * dt, collision_system)

        self.move_y(dy * self.speed * dt, collision_system)

    def move_x(self, amount, collision_system):

        self.x += amount

        self.rect.x = round(self.x)

        if collision_system.check_collision(self.rect):

            if amount > 0:
                self.rect.right = min(
                    obstacle.left
                    for obstacle in collision_system.obstacles
                    if self.rect.colliderect(obstacle)
                )

            elif amount < 0:
                self.rect.left = max(
                    obstacle.right
                    for obstacle in collision_system.obstacles
                    if self.rect.colliderect(obstacle)
                )

            self.x = float(self.rect.x)

        self.x = max(
            0,
            min(self.x, WORLD_WIDTH - self.width)
        )

        self.rect.x = round(self.x)

    def move_y(self, amount, collision_system):

        self.y += amount

        self.rect.y = round(self.y)

        if collision_system.check_collision(self.rect):

            if amount > 0:

                self.rect.bottom = min(
                    obstacle.top
                    for obstacle in collision_system.obstacles
                    if self.rect.colliderect(obstacle)
                )

            elif amount < 0:

                self.rect.top = max(
                    obstacle.bottom
                    for obstacle in collision_system.obstacles
                    if self.rect.colliderect(obstacle)
                )

            self.y = float(self.rect.y)

        self.y = max(
            0,
            min(self.y, WORLD_HEIGHT - self.height)
        )

        self.rect.y = round(self.y)

    def draw(self, screen, camera_x, camera_y):

        screen_x = self.rect.centerx - camera_x
        screen_y = self.rect.bottom - camera_y

        if self.image:

            image_rect = self.image.get_rect(
                midbottom=(screen_x, screen_y + 5)
            )

            screen.blit(
                self.image,
                image_rect
            )

        else:

            pygame.draw.rect(
                screen,
                (200, 30, 30),
                (
                    screen_x - self.width // 2,
                    screen_y - self.height,
                    self.width,
                    self.height
                )
            )
