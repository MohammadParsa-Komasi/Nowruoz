import pygame


class CollisionSystem:

    def __init__(self, world_width, world_height):

        self.world_width = world_width
        self.world_height = world_height

        self.obstacles = []

        self.reference_width = 1536
        self.reference_height = 864

        self.scale_x = world_width / self.reference_width
        self.scale_y = world_height / self.reference_height

    def add_obstacle(self, x, y, width, height):

        rect = pygame.Rect(
            round(x * self.scale_x),
            round(y * self.scale_y),
            round(width * self.scale_x),
            round(height * self.scale_y)
        )

        self.obstacles.append(rect)

    def check_collision(self, rect):

        for obstacle in self.obstacles:

            if rect.colliderect(obstacle):
                return True

        return False

    def draw_debug(self, screen, camera_x, camera_y):

        for obstacle in self.obstacles:

            pygame.draw.rect(
                screen,
                (255, 0, 0),
                obstacle.move(-camera_x, -camera_y),
                2
            )
