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
            x, y, self.width, self.height
        )

        self.direction = "front"

        self.frame_index = 0
        self.animation_timer = 0
        self.animation_speed = 0.12

        self.animations = {}

        self.load_animations()

    def load_animations(self):

        root = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        directions = [
            "front",
            "back",
            "left",
            "right"
        ]

        for direction in directions:

            self.animations[direction] = []

            folder = os.path.join(
                root,
                "assets",
                "images",
                "player",
                "animations",
                direction
            )

            for i in range(4):

                path = os.path.join(
                    folder,
                    f"{i}.png"
                )

                if os.path.exists(path):

                    image = pygame.image.load(
                        path
                    ).convert_alpha()

                    image = pygame.transform.smoothscale(
                        image,
                        PLAYER_IMAGE_SIZE
                    )

                    self.animations[direction].append(image)

    def update(self, dt, collision_system):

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

        moving = dx != 0 or dy != 0

        if moving:

            direction = pygame.Vector2(dx, dy).normalize()

            if abs(direction.x) > abs(direction.y):
                self.direction = "right" if direction.x > 0 else "left"
            else:
                self.direction = "front" if direction.y > 0 else "back"

            self.move_x(
                direction.x * self.speed * dt,
                collision_system
            )

            self.move_y(
                direction.y * self.speed * dt,
                collision_system
            )

            self.animation_timer += dt

            if self.animation_timer >= self.animation_speed:

                self.animation_timer = 0
                frames = self.animations.get(self.direction, [])

                if frames:
                    self.frame_index = (
                        self.frame_index + 1
                    ) % len(frames)

        else:

            self.frame_index = 0
            self.animation_timer = 0

    def move_x(self, amount, collision_system):

        new_x = self.x + amount

        test_rect = self.rect.copy()
        test_rect.x = round(new_x)

        if not collision_system.check_collision(test_rect):
            self.x = new_x
            self.rect.x = round(self.x)

    def move_y(self, amount, collision_system):

        new_y = self.y + amount

        test_rect = self.rect.copy()
        test_rect.y = round(new_y)

        if not collision_system.check_collision(test_rect):
            self.y = new_y
            self.rect.y = round(self.y)

    def draw(self, screen, camera_x, camera_y):

        frames = self.animations.get(
            self.direction,
            []
        )

        screen_x = self.rect.centerx - camera_x
        screen_y = self.rect.bottom - camera_y

        if frames:

            image = frames[
                self.frame_index % len(frames)
            ]

            image_rect = image.get_rect(
                midbottom=(screen_x, screen_y + 5)
            )

            screen.blit(image, image_rect)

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
