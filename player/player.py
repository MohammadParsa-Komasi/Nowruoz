import pygame
import os


class Player:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)

        self.width = 42
        self.height = 58

        self.speed = 250

        self.rect = pygame.Rect(
            x,
            y,
            self.width,
            self.height
        )

        image_path = os.path.join(
            os.path.dirname(__file__),
            "..",
            "assets",
            "images",
            "player",
            "idle.png"
        )

        image_path = os.path.abspath(image_path)

        self.image = pygame.image.load(
            image_path
        ).convert_alpha()

        self.image = pygame.transform.smoothscale(
            self.image,
            (88, 110)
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

            self.x += direction.x * self.speed * dt
            self.y += direction.y * self.speed * dt

        self.x = max(
            0,
            min(self.x, 2560 - self.width)
        )

        self.y = max(
            0,
            min(self.y, 1440 - self.height)
        )

        self.rect.topleft = (
            round(self.x),
            round(self.y)
        )

    def draw(self, screen, camera_x, camera_y):
        shadow = pygame.Rect(
            self.rect.centerx - 24 - camera_x,
            self.rect.bottom - 10 - camera_y,
            48,
            13
        )

        pygame.draw.ellipse(
            screen,
            (45, 55, 40),
            shadow
        )

        image_rect = self.image.get_rect(
            midbottom=(
                self.rect.centerx - camera_x,
                self.rect.bottom + 5 - camera_y
            )
        )

        screen.blit(
            self.image,
            image_rect
        )
