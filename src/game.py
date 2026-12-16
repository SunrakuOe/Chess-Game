import pygame
from const import *


class Game:
    def __init__(self):
        pass

    # Show methodes
    def show_bg(self, surface):
        for row in range(ROWS):
            for col in range(COLS):
                if (row + col) % 2 == 0:
                    color = (238,238,210)  # lighter mint
                else:
                    color = (118,150,86)  # darker mint

                # (where we are gonna start in the x axis, where we are gonna start in the y axis, how much you want to go in the x, how much you want to go in the y)
                rect = (row * SQSIZE, col * SQSIZE, SQSIZE, SQSIZE)

                pygame.draw.rect(surface, color, rect)
