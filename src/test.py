import chess

# Create a chess board
board = chess.Board()

moves = ["e4", "c6", "d4", "d5", "Nc3", "a6", "Bd3", "dxe4", "Nxe4", "Nf6", "Nxf6", "exf6"]
for move in moves:
    print(board)
    print("\n\n")
    board.push_san(move)