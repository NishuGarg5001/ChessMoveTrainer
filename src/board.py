from squares import Square # type: ignore
from pieces import Pawn, Knight, Bishop, Rook, Queen, King # type: ignore
import chess # type: ignore

class LogicBoard:
    def __init__(self):
        self.board = chess.Board()

class VisualBoard:
    def __init__(self, logicalboard):
        self.files = ["a", "b", "c", "d", "e", "f", "g", "h"]
        self.ranks = ["1", "2", "3", "4", "5", "6", "7", "8"]
        self.squares = {f"{file}{rank}":None for file in self.files for rank in self.ranks}
        self.pieces = {
                        "wp1":None,
                        "wp2":None,
                        "wp3":None,
                        "wp4":None,
                        "wp5":None,
                        "wp6":None,
                        "wp7":None,
                        "wp8":None,
                        "wn1":None,
                        "wn2":None,
                        "wb1":None,
                        "wb2":None,
                        "wr1":None,
                        "wr2":None,
                        "wq":None,
                        "wk":None,
                        "bp1":None,
                        "bp2":None,
                        "bp3":None,
                        "bp4":None,
                        "bp5":None,
                        "bp6":None,
                        "bp7":None,
                        "bp8":None,
                        "bn1":None,
                        "bn2":None,
                        "bb1":None,
                        "bb2":None,
                        "br1":None,
                        "br2":None,
                        "bq":None,
                        "bk":None,
        }
        self.logicalboard = logicalboard
        self._create_board()
        self._set_pieces()
        self._connect_squares()
        self.generate_valid_moves("white")

    def _create_board(self):
        for rank in self.ranks:
            for file in self.files:
                position = f"{file}{rank}"
                self.squares[position] = Square(position)

    def _set_pieces(self):
        for rank, file in zip(self.ranks, self.files):
            self.pieces[f"wp{rank}"] = Pawn(f"wp{rank}", "white", f"{file}2")
            self.pieces[f"bp{rank}"] = Pawn(f"bp{rank}", "black", f"{file}7")
            self.squares[f"{file}2"].piece = self.pieces[f"wp{rank}"]
            self.squares[f"{file}7"].piece = self.pieces[f"bp{rank}"]

        self.pieces["wn1"] = Knight("wn1", "white", "b1")
        self.pieces["wn2"] = Knight("wn2", "white", "g1")
        self.pieces["bn1"] = Knight("bn1", "black", "b8")
        self.pieces["bn2"] = Knight("bn2", "black", "g8")
        self.squares["b1"].piece = self.pieces["wn1"]
        self.squares["g1"].piece = self.pieces["wn2"]
        self.squares["b8"].piece = self.pieces["bn1"]
        self.squares["g8"].piece = self.pieces["bn2"]

        self.pieces["wb1"] = Bishop("wb1", "white", "c1")
        self.pieces["wb2"] = Bishop("wb2", "white", "f1")
        self.pieces["bb1"] = Bishop("bb1", "black", "c8")
        self.pieces["bb2"] = Bishop("bb2", "black", "f8")
        self.squares["c1"].piece = self.pieces["wb1"]
        self.squares["f1"].piece = self.pieces["wb2"]
        self.squares["c8"].piece = self.pieces["bb1"]
        self.squares["f8"].piece = self.pieces["bb2"]

        self.pieces["wr1"] = Rook("wr1", "white", "a1")
        self.pieces["wr2"] = Rook("wr2", "white", "h1")
        self.pieces["br1"] = Rook("br1", "black", "a8")
        self.pieces["br2"] = Rook("br2", "black", "h8")
        self.squares["a1"].piece = self.pieces["wr1"]
        self.squares["h1"].piece = self.pieces["wr2"]
        self.squares["a8"].piece = self.pieces["br1"]
        self.squares["h8"].piece = self.pieces["br2"]

        self.pieces["wq"] = Queen("wq", "white", "d1")
        self.pieces["bq"] = Queen("bq", "black", "d8")
        self.pieces["wk"] = King("wk", "white", "e1")
        self.pieces["bk"] = King("bk", "black", "e8")
        self.squares["d1"].piece = self.pieces["wq"]
        self.squares["d8"].piece = self.pieces["bq"]
        self.squares["e1"].piece = self.pieces["wk"]
        self.squares["e8"].piece = self.pieces["bk"]

    def _connect_squares(self):
        for rank in self.ranks:
            for file in self.files:
                current_square = self.squares[f"{file}{rank}"]
                if int(rank) < 8:
                    up_rank = str(int(rank)+1)
                    current_square.up = self.squares[f"{file}{up_rank}"]
                if int(rank) > 1:
                    down_rank = str(int(rank)-1)
                    current_square.down = self.squares[f"{file}{down_rank}"]
                if file != "a":
                    left_file = chr(ord(file)-1)
                    current_square.left = self.squares[f"{left_file}{rank}"]
                if file != "h":
                    right_file = chr(ord(file)+1)
                    current_square.right = self.squares[f"{right_file}{rank}"]

    def generate_valid_moves(self, color):
        if color == "white":
            pieces = [self.pieces[name] for name in ["wp1", "wp2", "wp3", "wp4", "wp5", "wp6", "wp7", "wp8",
                                                     "wn1", "wn2", "wb1", "wb2", "wr1", "wr2", "wq", "wk"] if self.pieces[name] != None]
        else:
            pieces = [self.pieces[name] for name in ["bp1", "bp2", "bp3", "bp4", "bp5", "bp6", "bp7", "bp8",
                                                     "bn1", "bn2", "bb1", "bb2", "br1", "br2", "bq", "bk"] if self.pieces[name] != None]
        for piece in pieces:
            if piece:
                piece.valid_moves = [self.logicalboard.san(move) for move in self.logicalboard.legal_moves if move.from_square == getattr(chess, f"{piece.position[0].upper()}{piece.position[1]}")]
                piece.valid_squares = [chess.square_name(move.to_square) for move in self.logicalboard.legal_moves if move.from_square == getattr(chess, f"{piece.position[0].upper()}{piece.position[1]}")]

    def get_all_valid_moves(self, color=None):
        all_valid_moves = []
        if not color:
            for piece in self.pieces.values():
                if piece:
                    for move in piece.valid_moves:
                        all_valid_moves.append(move)
        else:
            if color == "white":
                pieces = [self.pieces[name] for name in ["wp1", "wp2", "wp3", "wp4", "wp5", "wp6", "wp7", "wp8",
                                                         "wn1", "wn2", "wb1", "wb2", "wr1", "wr2", "wq", "wk"] if self.pieces[name] != None]
            else:
                pieces = [self.pieces[name] for name in ["bp1", "bp2", "bp3", "bp4", "bp5", "bp6", "bp7", "bp8",
                                                         "bn1", "bn2", "bb1", "bb2", "br1", "br2", "bq", "bk"] if self.pieces[name] != None]
            for piece in pieces:
                for move in piece.valid_moves:
                    all_valid_moves.append(move)
        return all_valid_moves