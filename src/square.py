class Square:
    def __init__(self, row, col, piece=None):
        self.row = row
        self.col = col
        self.piece = piece

    def has_piece(self):
        return self.piece != None

    def is_empty(self):
        return not self.has_piece()

    def has_rival_piece(self, color):
        return self.has_piece() and self.piece.color != color

    def is_empty_or_rival(self, color):
        return self.is_empty() or self.has_rival_piece(color)

    def has_team_piece(self, color):
        return self.has_piece() and self.piece.color == color

    @staticmethod
    def in_range(*args):
        for arg in args:
            if 0 < arg > 7:
                return False
        return True

    def __eq__(self, value):
        if not isinstance(value, Square):
            return False
        return self.row == value.row and self.col == value.col
