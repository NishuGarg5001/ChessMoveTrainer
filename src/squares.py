from constants import LIGHT_BROWN, DARK_BROWN # type: ignore

class Square:
    def __init__(self, position, piece=None):
        self.position = position
        self.color = DARK_BROWN if (ord(position[0]) - ord('a') + int(position[1]) - 1) % 2 == 0 else LIGHT_BROWN
        self.piece = piece
        self.up = None
        self.down = None
        self.left = None
        self.right = None

    def __eq__(self, other):
        if isinstance(other, Square):
            return self.position == other.position
        return False