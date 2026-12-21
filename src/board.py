from const import *
from square import Square
from piece import *
from move import Move


class Board:
    def __init__(self):
        self.squares = [[0] * 8 for _ in range(COLS)]
        self.last_move = None
        self._create()
        self._add_pieces("white")
        self._add_pieces("black")

    def move(self, piece:Piece, move:Move):
        initial = move.initial
        final = move.final

        self.squares[initial.row][initial.col].piece = None
        self.squares[final.row][final.col].piece = piece

        piece.moved = True

        piece.clear_moves()

        self.last_move = move

    def valid_move(self, piece:Piece, move:Move):
        return move in piece.moves

    def calc_moves(self, piece: Piece, row: int, col: int):
        # NOTE: this method is gonna calculate all the possible(valid) moves of an specific piece on a specific positon

        def knight_moves():
            # there are max 8 possible moves of a knight
            # print(piece.moves)
            possible_moves = [
                (row + 2, col + 1),
                (row + 2, col - 1),
                (row - 2, col + 1),
                (row - 2, col - 1),
                (row + 1, col + 2),
                (row + 1, col - 2),
                (row - 1, col + 2),
                (row - 1, col - 2),
            ]
            # possible_moves = [(1,3)]

            for possible_move in possible_moves:
                possible_move_row, possible_move_col = possible_move

                if Square.in_range(possible_move_row, possible_move_col):
                    if self.squares[possible_move_row][
                        possible_move_col
                    ].is_empty_or_rival(piece.color):
                        initial = Square(row, col)
                        final = Square(possible_move_row, possible_move_col)
                        move = Move(initial, final)
                        piece.add_move(move)

        # TODO: add logic for promotion and el pasant
        def pawn_moves():
            # steps
            steps = 1 if piece.moved else 2

            # vertical moves
            start = row + piece.dir
            end = row + (
                piece.dir * (steps + 1)
            )  # the end step exclusive - exclusive because if we take it inclusive then it will be difficult to write the for loop below because for whites we have to do -1 in the end and for black we have to do +1. so it will be a little more messy there so we did it here (make the end exclusive)

            # print("Steps: ", start, end)

            for move_row in range(start, end, piece.dir):
                if Square.in_range(move_row):
                    if self.squares[move_row][col].is_empty():
                        initial = Square(row, col)
                        final = Square(move_row, col)
                        move = Move(initial, final)
                        piece.add_move(move)
                    else:
                        # we are blocked
                        break
                else:
                    # no possible squares to go
                    break

            # diagonal moves
            diagonal_moves = [(row + piece.dir, col - 1), (row + piece.dir, col + 1)]

            for diagonal_move in diagonal_moves:
                diagonal_move_row, diagonal_move_col = diagonal_move
                if Square.in_range(diagonal_move_row, diagonal_move_col):
                    if self.squares[diagonal_move_row][
                        diagonal_move_col
                    ].has_rival_piece(piece.color):
                        initial = Square(row, col)
                        final = Square(diagonal_move_row, diagonal_move_col)
                        move = Move(initial, final)
                        piece.add_move(move)

        def straightline_move(incrs: list):
            for row_incr, col_incr in incrs:
                possible_move_row = row + row_incr
                possible_move_col = col + col_incr

                # add every possible move in the direction
                while True:
                    # cheching if the square is a valid (withing the board or not)
                    if Square.in_range(possible_move_row, possible_move_col):
                        initial = Square(row, col)
                        final = Square(possible_move_row, possible_move_col)
                        move = Move(initial, final)
                        temp_square = self.squares[possible_move_row][possible_move_col]
                        if temp_square.has_piece():
                            if temp_square.has_rival_piece(piece.color):
                                piece.add_move(move)
                            break
                        else:
                            piece.add_move(move)
                            possible_move_row += row_incr
                            possible_move_col += col_incr
                    else:
                        break

        # add logic for castling
        def king_move():
            possible_moves = [
                (row + 1, col),
                (row + 1, col + 1),
                (row + 1, col - 1),
                (row, col + 1),
                (row, col - 1),
                (row - 1, col + 1),
                (row - 1, col - 1),
                (row - 1, col),
            ]

            for possible_move_row, possible_move_col in possible_moves:
                if Square.in_range(possible_move_row, possible_move_col):
                    initial = Square(row, col)
                    final = Square(possible_move_row, possible_move_col)
                    move = Move(initial, final)
                    temp_square = self.squares[possible_move_row][possible_move_col]
                    if temp_square.is_empty_or_rival(piece.color):
                        piece.add_move(move)

        if isinstance(piece, Pawn):
            pawn_moves()
        elif isinstance(piece, Rook):
            straightline_move([(1, 0), (-1, 0), (0, 1), (0, -1)])
        elif isinstance(piece, Knight):
            knight_moves()
        elif isinstance(piece, Bishop):
            straightline_move([(1, 1), (1, -1), (-1, 1), (-1, -1)])
        elif isinstance(piece, Queen):
            straightline_move(
                [(1, 1), (1, -1), (-1, 1), (-1, -1), (1, 0), (-1, 0), (0, 1), (0, -1)]
            )
        elif isinstance(piece, King):
            king_move()

    def _create(self):
        for row in range(ROWS):
            for col in range(COLS):
                self.squares[row][col] = Square(row, col)

    def _add_pieces(self, color):
        row_pawn, row_other = (6, 7) if color == "white" else (1, 0)

        # all pawns
        for col in range(COLS):
            self.squares[row_pawn][col] = Square(row_pawn, col, Pawn(color))

        # rook
        self.squares[row_other][0] = Square(row_other, 0, Rook(color))
        self.squares[row_other][7] = Square(row_other, 7, Rook(color))

        # knights
        self.squares[row_other][1] = Square(row_other, 1, Knight(color))
        self.squares[row_other][6] = Square(row_other, 6, Knight(color))

        # bishop
        self.squares[row_other][2] = Square(row_other, 2, Bishop(color))
        self.squares[row_other][5] = Square(row_other, 5, Bishop(color))

        # queen
        self.squares[row_other][3] = Square(row_other, 3, Queen(color))

        # king
        self.squares[row_other][4] = Square(row_other, 4, King(color))