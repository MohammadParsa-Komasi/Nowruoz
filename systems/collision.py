import pygame


class CollisionSystem:

    def __init__(self):
        self.obstacles = []

    def add_obstacle(self, x, y, width, height):
        obstacle = pygame.Rect(
            x,
            y,
            width,
            height
        )

        self.obstacles.append(obstacle)

    def check_collision(self, rect):
        for obstacle in self.obstacles:
            if rect.colliderect(obstacle):
                return True

        return False

    def draw_debug(self, screen, camera_x, camera_y):
        for obstacle in self.obstacles:
            visible_rect = obstacle.move(
                -camera_x,
                -camera_y
            )

            pygame.draw.rect(
                screen,
                (255, 0, 0),
                visible_rect,
                2
            )
