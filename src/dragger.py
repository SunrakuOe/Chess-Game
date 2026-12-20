from const import *
import pygame


class Dragger:

    def __init__(self):
        self.mouseX = 0
        self.mouseY = 0
        self.initial_col = 0
        self.initioal_row = 0
        self.piece = None
        self.dragging = False
    # blit method
    def update_blit(self, surface):
        # TODO: to increase the size of the piece texture while dragging
        texture = self.piece.texture

        # img
        img = pygame.image.load(texture)
        image_center = (self.mouseX, self.mouseY)
        self.piece.texture_rect = img.get_rect(center=image_center)
        # print(self.piece.texture_rect)
        # blit
        surface.blit(img, self.piece.texture_rect)


    # other methods

    def update_mouse(self, pos):
        self.mouseX, self.mouseY = pos

    def save_initial(self, pos):
        self.initial_col = pos[0] // SQSIZE
        self.initial_row = pos[1] // SQSIZE

    def drag_piece(self, piece):
        self.piece = piece
        self.dragging = True

    def undrag_piece(self):
        self.piece = None
        self.dragging = False
