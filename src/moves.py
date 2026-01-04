from squares import Square # type: ignore
from pieces import Pawn, Knight, Bishop, Rook, Queen, King

class Move:
    def __init__(self, prev_sq, next_sq):
        self.prev_sq = prev_sq
        self.next_sq = next_sq

    def __eq__(self, other):
        if isinstance(other, Move):
            return (self.prev_sq.position == other.prev_sq.position and
                    self.next_sq.position == other.next_sq.position)
        return False