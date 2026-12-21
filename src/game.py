import pygame
from const import *
from board import Board
from dragger import Dragger


class Game:
    def __init__(self):
        self.board = Board()
        self.dragger = Dragger()
        self.next_player = "white"
        self.hovered_square = None

    # Show methodes
    def show_bg(self, surface):
        for row in range(ROWS):
            for col in range(COLS):
                if (row + col) % 2 == 0:
                    color = (238, 238, 210)  # lighter mint
                else:
                    color = (118, 150, 86)  # darker mint

                # (where we are gonna start in the x axis, where we are gonna start in the y axis, how much you want to go in the x, how much you want to go in the y)
                rect = (row * SQSIZE, col * SQSIZE, SQSIZE, SQSIZE)

                pygame.draw.rect(surface, color, rect)

    def show_pieces(self, surface):
        for row in range(ROWS):
            for col in range(COLS):
                if self.board.squares[row][col].has_piece():
                    piece = self.board.squares[row][col].piece

                    # all pieces except the dragger piece should displayed
                    if piece is not self.dragger.piece:
                        img = pygame.image.load(piece.texture)
                        img_center = (
                            col * SQSIZE + SQSIZE // 2,
                            row * SQSIZE + SQSIZE // 2,
                        )
                        # TODO: What does the get_rect() method of pygame actually give
                        piece.texture_rect = img.get_rect(center=img_center)
                        surface.blit(img, piece.texture_rect)

    def show_moves(self, surface):
        if self.dragger.dragging:
            piece = self.dragger.piece

            for move in piece.moves:
                color = (
                    "#C86464"
                    if (move.final.row + move.final.col) % 2 == 0
                    else "#C84646"
                )
                rect = (
                    move.final.col * SQSIZE,
                    move.final.row * SQSIZE,
                    SQSIZE,
                    SQSIZE,
                )

                pygame.draw.rect(surface, color, rect)

    def show_last_move(self, surface):
        if self.board.last_move:
            initial = self.board.last_move.initial
            final = self.board.last_move.final

            for square in [initial, final]:
                color = (244, 247, 116) if (square.row + square.col) % 2 == 0 else (172, 195, 51)

                rect = (square.col * SQSIZE, square.row * SQSIZE, SQSIZE, SQSIZE)
                pygame.draw.rect(surface, color, rect)

    def show_hover(self, surface):
        
        if self.hovered_square:

            color = (180, 180, 180)
            rect = (self.hovered_square.col * SQSIZE, self.hovered_square.row * SQSIZE, SQSIZE, SQSIZE)

            #blti
            pygame.draw.rect(surface, color, rect, width=3)

    # other methods
    def toggle_turn(self):
        self.next_player = "white" if self.next_player == "black" else "black"

    def set_hover(self, row, col):
        self.hovered_square = self.board.squares[row][col]