import pygame
import os


class Player:

    def __init__(self, x, y):

        self.x = float(x)
        self.y = float(y)

        self.width = 42
        self.height = 58

        self.speed = 220

        self.direction = "down"
        self.moving = False
        self.animation_timer = 0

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

    def handle_movement(self, dt):

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        self.moving = False

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= 1

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += 1

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1

        if dx != 0 or dy != 0:

            self.moving = True

            vector = pygame.Vector2(dx, dy).normalize()

            self.x += vector.x * self.speed * dt
            self.y += vector.y * self.speed * dt

        self.x = max(0, min(self.x, 1280 - self.width))
        self.y = max(0, min(self.y, 720 - self.height))

        self.rect.topleft = (
            round(self.x),
            round(self.y)
        )

        if self.moving:
            self.animation_timer += dt

    def update(self, dt):

        self.handle_movement(dt)

    def draw(self, screen):

        shadow = pygame.Rect(
            self.rect.centerx - 24,
            self.rect.bottom - 10,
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
                self.rect.centerx,
                self.rect.bottom + 5
            )
        )

        screen.blit(
            self.image,
            image_rect
        )
