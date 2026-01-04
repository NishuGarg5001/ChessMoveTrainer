import pygame # type: ignore
from constants import SQUARE_SIZE # type: ignore
import os

class Piece:
    def __init__(self, name, color, position=None):
        self.name = name
        self.color = color
        self.position = position
        self.valid_moves = []
        self.valid_squares = []
        self.path = []

class Pawn(Piece):
    def __init__(self, name, color, position=None):
        super().__init__(name, color, position)
        image_path = os.path.join("assets", "images", "imgs-80px", f"{self.color}_pawn.png")
        self.image = pygame.transform.scale(pygame.image.load(image_path), (SQUARE_SIZE, SQUARE_SIZE))

class Knight(Piece):
    def __init__(self, name, color, position=None):
        super().__init__(name, color, position)
        image_path = os.path.join("assets", "images", "imgs-80px", f"{self.color}_knight.png")
        self.image = pygame.transform.scale(pygame.image.load(image_path), (SQUARE_SIZE, SQUARE_SIZE))

class Bishop(Piece):
    def __init__(self, name, color, position=None):
        super().__init__(name, color, position)
        image_path = os.path.join("assets", "images", "imgs-80px", f"{self.color}_bishop.png")
        self.image = pygame.transform.scale(pygame.image.load(image_path), (SQUARE_SIZE, SQUARE_SIZE))

class Rook(Piece):
    def __init__(self, name, color, position=None):
        super().__init__(name, color, position)
        image_path = os.path.join("assets", "images", "imgs-80px", f"{self.color}_rook.png")
        self.image = pygame.transform.scale(pygame.image.load(image_path), (SQUARE_SIZE, SQUARE_SIZE))
class Queen(Piece):
    def __init__(self, name, color, position=None):
        super().__init__(name, color, position)
        image_path = os.path.join("assets", "images", "imgs-80px", f"{self.color}_queen.png")
        self.image = pygame.transform.scale(pygame.image.load(image_path), (SQUARE_SIZE, SQUARE_SIZE))
class King(Piece):
    def __init__(self, name, color, position=None):
        super().__init__(name, color, position)
        image_path = os.path.join("assets", "images", "imgs-80px", f"{self.color}_king.png")
        self.image = pygame.transform.scale(pygame.image.load(image_path), (SQUARE_SIZE, SQUARE_SIZE))