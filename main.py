import pygame
import sys

from settings import *
from scenes.menu import MainMenu
from scenes.game_scene import GameScene

pygame.init()

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption(GAME_TITLE)

clock = pygame.time.Clock()

menu = MainMenu(screen)
game_scene = None

current_scene = "menu"

running = True

while running:

    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if current_scene == "menu":

            if event.type == pygame.MOUSEBUTTONDOWN:

                action = menu.handle_event(event)

                if action == "start":
                    game_scene = GameScene(screen)
                    current_scene = "game"

                elif action == "exit":
                    running = False

        elif current_scene == "game":

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    current_scene = "menu"

            game_scene.handle_event(event)

    if current_scene == "menu":
        menu.draw()

    elif current_scene == "game":
        game_scene.update(dt)
        game_scene.draw()

    pygame.display.flip()

pygame.quit()
sys.exit()
