from constants import SQUARE_SIZE # type: ignore

class Mouse:
    def __init__(self):
        self.pos = (0, 0)  # Initial mouse position
        self.piece = None
        self.clicked_square = None
        self.target_square = None

    def _get_sq(self, board, player):
        mouse_x, mouse_y = self.pos
        for i, rank in enumerate(board.ranks):  # Loop through ranks
            for j, file in enumerate(board.files):  # Loop through files
                if player == "white":
                    x = j * SQUARE_SIZE
                    y = (7 - i) * SQUARE_SIZE
                else:
                    x = (7 - j) * SQUARE_SIZE
                    y = i * SQUARE_SIZE
                # Check if the mouse position is within the square
                if x <= mouse_x <= x + SQUARE_SIZE and y <= mouse_y <= y + SQUARE_SIZE:
                    return board.squares[f"{file}{rank}"]  # Return the square object
        return None  # If no square is found