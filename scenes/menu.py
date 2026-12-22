import pygame
import arabic_reshaper
from bidi.algorithm import get_display
import math


class MainMenu:

    def __init__(self, screen):

        self.screen = screen
        self.width, self.height = screen.get_size()

        self.title_font = pygame.font.Font(
            "assets/fonts/Vazirmatn-Bold.ttf",
            55
        )

        self.font = pygame.font.Font(
            "assets/fonts/Vazirmatn-Medium.ttf",
            28
        )

        self.buttons = [
            ("شروع بازی", "start"),
            ("ادامه بازی", "continue"),
            ("انتخاب شخصیت", "character"),
            ("تنظیمات", "settings"),
            ("خروج", "exit")
        ]

        self.selected = None

        self.button_rects = []

        self.background = pygame.Surface(
            (self.width, self.height)
        )

        self.background.fill((105, 170, 190))

        self.create_background()

    def create_background(self):

        self.background.fill((105, 170, 190))

        pygame.draw.circle(
            self.background,
            (255, 220, 130),
            (self.width - 150, 130),
            65
        )

        pygame.draw.rect(
            self.background,
            (90, 150, 90),
            (0, self.height // 2, self.width, self.height // 2)
        )

        for x in range(0, self.width, 130):

            pygame.draw.circle(
                self.background,
                (55, 110, 65),
                (x, self.height // 2 + 20),
                85
            )

    def draw_button(self, text, y, action):

        rect = pygame.Rect(
            self.width // 2 - 150,
            y,
            300,
            55
        )

        mouse = pygame.mouse.get_pos()

        hover = rect.collidepoint(mouse)

        color = (245, 190, 100) if hover else (45, 105, 75)

        pygame.draw.rect(
            self.screen,
            color,
            rect,
            border_radius=15
        )

        label = self.render_persian(
            text,
            self.font,
            (255, 255, 255)
        )

        self.screen.blit(
            label,
            label.get_rect(center=rect.center)
        )

        return rect

    def draw(self):

        self.screen.blit(self.background, (0, 0))

        title = self.render_persian(
            "ماجراجویی نوروزی",
            self.title_font,
            (255, 245, 215)
        )

        title_rect = title.get_rect(
            center=(self.width // 2, 110)
        )

        self.screen.blit(title, title_rect)

        self.button_rects = []

        for i, (text, action) in enumerate(self.buttons):

            y = 230 + i * 75

            rect = self.draw_button(text, y, action)

            self.button_rects.append((rect, action))

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            for rect, action in self.button_rects:

                if rect.collidepoint(event.pos):

                    return action

    def render_persian(self, text, font, color):

        reshaped_text = arabic_reshaper.reshape(text)

        bidi_text = get_display(reshaped_text)

        return font.render(
            bidi_text,
            True,
            color
        )
