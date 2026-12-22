import pygame

from settings import *


class MainMenu:

    def __init__(self, screen):

        self.screen = screen

        self.font = pygame.font.SysFont(
            "Arial",
            48,
            bold=True
        )

        self.button_font = pygame.font.SysFont(
            "Arial",
            30
        )

        self.start_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 150,
            320,
            300,
            70
        )

        self.exit_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 150,
            420,
            300,
            70
        )

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if self.start_button.collidepoint(event.pos):
                    return "start"

                if self.exit_button.collidepoint(event.pos):
                    return "exit"

        return None

    def draw(self):

        self.screen.fill(
            (110, 180, 110)
        )

        title = self.font.render(
            "NOWRUZ ADVENTURE",
            True,
            (255, 255, 255)
        )

        title_rect = title.get_rect(
            center=(SCREEN_WIDTH // 2, 180)
        )

        self.screen.blit(
            title,
            title_rect
        )

        pygame.draw.rect(
            self.screen,
            (40, 130, 60),
            self.start_button,
            border_radius=15
        )

        pygame.draw.rect(
            self.screen,
            (150, 40, 40),
            self.exit_button,
            border_radius=15
        )

        start_text = self.button_font.render(
            "START GAME",
            True,
            (255, 255, 255)
        )

        exit_text = self.button_font.render(
            "EXIT",
            True,
            (255, 255, 255)
        )

        self.screen.blit(
            start_text,
            start_text.get_rect(
                center=self.start_button.center
            )
        )

        self.screen.blit(
            exit_text,
            exit_text.get_rect(
                center=self.exit_button.center
            )
        )
