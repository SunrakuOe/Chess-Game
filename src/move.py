from square import Square
class Move:
    def __init__(self, initial:Square, final: Square):
        self.initial =  initial
        self.final = final

    def __eq__(self, value):
        if not isinstance(value, Move):
            return False
        return self.initial == value.initial and self.final == value.final

