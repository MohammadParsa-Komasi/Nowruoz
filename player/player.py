import pygame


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

        self.color = (40, 120, 190)

        self.rect = pygame.Rect(
            x,
            y,
            self.width,
            self.height
        )

    def handle_movement(self, dt):

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        self.moving = False

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= 1
            self.direction = "up"

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += 1
            self.direction = "down"

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1
            self.direction = "left"

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1
            self.direction = "right"

        if dx != 0 or dy != 0:

            self.moving = True

            vector = pygame.Vector2(dx, dy)

            vector = vector.normalize()

            self.x += vector.x * self.speed * dt
            self.y += vector.y * self.speed * dt

        self.rect.topleft = (
            round(self.x),
            round(self.y)
        )

        if self.moving:
            self.animation_timer += dt

    def draw(self, screen):

        shadow = pygame.Rect(
            self.rect.x + 5,
            self.rect.y + 48,
            34,
            12
        )

        pygame.draw.ellipse(
            screen,
            (35, 45, 35),
            shadow
        )

        pygame.draw.rect(
            screen,
            self.color,
            self.rect,
            border_radius=10
        )

        pygame.draw.circle(
            screen,
            (230, 190, 155),
            (
                self.rect.centerx,
                self.rect.y + 12
            ),
            12
        )

    def update(self, dt):

        self.handle_movement(dt)
