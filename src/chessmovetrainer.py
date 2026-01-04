import pygame # type: ignore
from constants import WIDTH, HEIGHT, SQUARE_SIZE # type: ignore
from pieces import Pawn, Knight, Bishop, Rook, Queen, King # type: ignore
from squares import Square # type: ignore
from board import LogicBoard, VisualBoard # type: ignore
from mouse import Mouse # type: ignore
import chess # type: ignore
from repertoire import wrepertoire, brepertoire
from time import sleep

class Game:
    def __init__(self, player, branch):
        pygame.init()
        self.screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
        pygame.display.set_caption('Chess')
        
        self.logic_board = LogicBoard()
        self.visual_board = VisualBoard(self.logic_board.board)
        self.mouse = Mouse()
        self.turn = "white"
        self.player = player
        self.branch = branch
        self.move_idx = 0
        self.move_sound = pygame.mixer.Sound('assets/sounds/move.wav')
        self.capture_sound = pygame.mixer.Sound('assets/sounds/capture.wav')

    def draw_board(self):
        for i, rank in enumerate(self.visual_board.ranks):  # Loop through ranks
            for j, file in enumerate(self.visual_board.files):  # Loop through files
                square = self.visual_board.squares[f"{file}{rank}"] # Access the square object
                if self.player == "white":
                    x = j * SQUARE_SIZE  # Calculate x position
                    y = (7 - i) * SQUARE_SIZE  # Calculate y position (invert rank for screen coordinates)
                else:
                    x = (7 - j) * SQUARE_SIZE
                    y = i * SQUARE_SIZE
                pygame.draw.rect(self.screen, square.color, (x, y, SQUARE_SIZE, SQUARE_SIZE))  # Draw square
                if square.piece:
                    self.screen.blit(square.piece.image, (x, y))

    def draw_valid_moves(self):
        if self.mouse.piece:
            if self.player == "white":
                square_x_prev = self.visual_board.files.index(self.mouse.clicked_square.position[0]) * SQUARE_SIZE
                square_y_prev = (8 - int(self.mouse.clicked_square.position[1])) * SQUARE_SIZE
            else:
                 square_x_prev = (7 - self.visual_board.files.index(self.mouse.clicked_square.position[0])) * SQUARE_SIZE
                 square_y_prev = (int(self.mouse.clicked_square.position[1]) - 1) * SQUARE_SIZE

            highlight_surface = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
            highlight_surface.set_alpha(100)  # Adjust the alpha for transparency (0-255)
            highlight_surface.fill((200, 200, 0))  # Use your desired highlight color

            self.screen.blit(highlight_surface, (square_x_prev, square_y_prev))

            for square in self.mouse.piece.valid_squares:
                if self.player == "white":
                    square_x_next = self.visual_board.files.index(square[0]) * SQUARE_SIZE
                    square_y_next = (8 - int(square[1])) * SQUARE_SIZE
                else:
                    square_x_next = (7 - self.visual_board.files.index(square[0])) * SQUARE_SIZE
                    square_y_next = (int(square[1]) - 1) * SQUARE_SIZE
                
                # Create a semi-transparent surface for the highlight
                highlight_surface = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
                highlight_surface.set_alpha(100)  # Adjust the alpha for transparency (0-255)
                highlight_surface.fill((230, 230, 230))  # Use your desired highlight color
                
                # Blit the highlight onto the screen
                self.screen.blit(highlight_surface, (square_x_next, square_y_next))

    def is_valid_move(self):
        if self.mouse.target_square.position in self.mouse.piece.valid_squares:
            return True
        return False 
    
    def is_enpassant_capture(self):
        return self.logic_board.board.is_en_passant(chess.Move.from_uci(f"{self.mouse.clicked_square.position}{self.mouse.target_square.position}"))

    def run_game(self):
        running = True
        #print(f"{self.turn}:", self.board.get_all_valid_moves(self.turn))
        #print(f"{self.turn}:", len(self.visual_board.get_all_valid_moves()))
        while running:
            self.mouse.pos = pygame.mouse.get_pos()
            for event in pygame.event.get():

                if event.type == pygame.MOUSEBUTTONDOWN:
                    self.mouse.clicked_square = self.mouse._get_sq(self.visual_board, self.player)
                    if self.mouse.clicked_square and self.mouse.clicked_square.piece:  # Check if a piece is present
                        if self.mouse.clicked_square.piece.color == self.turn:  #Check if it is actually the player's turn
                            self.mouse.piece = self.mouse.clicked_square.piece  # Select the piece
                            self.mouse.clicked_square.piece = None  # Remove it from the square

                if event.type == pygame.MOUSEBUTTONUP:
                    self.mouse.target_square = self.mouse._get_sq(self.visual_board, self.player)
                    if self.mouse.target_square and self.mouse.piece:  # Check if a piece was selected
                        if self.is_valid_move() and self.logic_board.board.san(chess.Move.from_uci(f"{self.mouse.clicked_square.position}{self.mouse.target_square.position}")) == self.branch[self.move_idx]:
                            if self.mouse.target_square.piece:
                                self.visual_board.pieces[self.mouse.target_square.piece.name] = None
                                self.capture_sound.play()
                            else:
                                self.move_sound.play()
                            self.mouse.target_square.piece = self.mouse.piece  # Place the piece on the square
                            self.mouse.piece.position = self.mouse.target_square.position  # Update the piece's position
                            self.mouse.piece = None  # Deselect the piece
                            self.mouse.target_square.piece.path.append(self.mouse.target_square.position) #Update path of the moved piece
                            if self.is_enpassant_capture():
                                if self.turn == "white":
                                    self.visual_board.pieces[self.mouse.target_square.down.piece.name] = None
                                    self.mouse.target_square.down.piece = None
                                else:
                                    self.visual_board.pieces[self.mouse.target_square.up.piece.name] = None
                                    self.mouse.target_square.up.piece = None
                            if isinstance(self.mouse.target_square.piece, King):
                                if (self.mouse.target_square == self.mouse.clicked_square.right.right) or (self.mouse.target_square == self.mouse.clicked_square.left.left):
                                    if self.mouse.target_square.position == "g1":
                                        self.visual_board.squares["f1"].piece = self.visual_board.pieces["wr2"]
                                        self.visual_board.squares["h1"].piece = None
                                    elif self.mouse.target_square.position == "c1":
                                        self.visual_board.squares["d1"].piece = self.visual_board.pieces["wr1"]
                                        self.visual_board.squares["a1"].piece = None
                                    elif self.mouse.target_square.position == "g8":
                                        self.visual_board.squares["f8"].piece = self.visual_board.pieces["br2"]
                                        self.visual_board.squares["h8"].piece = None
                                    else:
                                        self.visual_board.squares["d8"].piece = self.visual_board.pieces["br1"]
                                        self.visual_board.squares["a8"].piece = None
                            if isinstance(self.mouse.target_square.piece, Pawn) and (self.mouse.target_square.position[1] == "1" or self.mouse.target_square.position[1] == "8"):
                                promotion = 1
                                promotion_choice = input("Enter Promotion Choice: ")
                                promotion_sq = self.mouse.target_square
                                name = self.mouse.target_square.piece.name
                                if promotion_choice == "q":
                                    self.visual_board.squares[promotion_sq.position].piece = Queen(name, self.turn, promotion_sq.position)
                                elif promotion_choice == "r":
                                    self.visual_board.squares[promotion_sq.position].piece = Rook(name, self.turn, promotion_sq.position)
                                elif promotion_choice == "b":
                                    self.visual_board.squares[promotion_sq.position].piece = Bishop(name, self.turn, promotion_sq.position)
                                elif promotion_choice == "n":
                                    self.visual_board.squares[promotion_sq.position].piece = Knight(name, self.turn, promotion_sq.position)
                                self.visual_board.pieces[name] = self.visual_board.squares[promotion_sq.position].piece
                            else:
                                promotion = 0
                                promotion_choice = None
                            if promotion == 1:
                                if promotion_choice == "q":
                                    promotion_choice = "QUEEN"
                                elif promotion_choice == "r":
                                    promotion_choice = "ROOK"
                                elif promotion_choice == "b":
                                    promotion_choice = "BISHOP"
                                elif promotion_choice == "n":
                                    promotion_choice = "KNIGHT"
                                self.logic_board.board.push(chess.Move(getattr(chess, f"{self.mouse.clicked_square.position[0].upper()}{self.mouse.clicked_square.position[1]}"), getattr(chess, f"{self.mouse.target_square.position[0].upper()}{self.mouse.target_square.position[1]}"), promotion=getattr(chess, promotion_choice)))
                            else:
                                self.logic_board.board.push(chess.Move(getattr(chess, f"{self.mouse.clicked_square.position[0].upper()}{self.mouse.clicked_square.position[1]}"), getattr(chess, f"{self.mouse.target_square.position[0].upper()}{self.mouse.target_square.position[1]}")))
                            self.move_idx += 1
                            self.turn = "black" if self.turn == "white" else "white"
                            self.visual_board.generate_valid_moves(self.turn)
                        else:
                            self.mouse.clicked_square.piece = self.mouse.piece
                            self.mouse.piece = None
                else:
                    checkmate = 0
                if event.type == pygame.QUIT:
                    running = False

            if len(self.visual_board.get_all_valid_moves(self.turn)) == 0:
                print("CHECKMATE!!!!")
                running = False
                checkmate = 1
            else:
                checkmate = 0

            #Computer's turn here
            if self.turn != self.player and self.move_idx < len(self.branch):
                computer_move = self.branch[self.move_idx]
                computer_move_uci = self.logic_board.board.parse_san(computer_move)
                old_sq = chess.square_name(computer_move_uci.from_square)
                new_sq = chess.square_name(computer_move_uci.to_square)
                piece = self.visual_board.squares[old_sq].piece
                self.visual_board.squares[new_sq].piece = piece
                piece.position = new_sq
                self.visual_board.squares[old_sq].piece = None
                self.logic_board.board.push_san(computer_move)
                self.move_idx += 1
                self.turn = "black" if self.turn == "white" else "white" 
                self.visual_board.generate_valid_moves(self.turn)
                
            self.draw_board()
            self.draw_valid_moves()

            if self.mouse.piece:
                piece_x = self.mouse.pos[0] - SQUARE_SIZE // 2
                piece_y = self.mouse.pos[1] - SQUARE_SIZE // 2
                self.screen.blit(self.mouse.piece.image, (piece_x, piece_y))

            pygame.display.flip()
            if self.move_idx >= len(self.branch):
                sleep(0.3)
                break
        pygame.quit()

class Main:
    def __init__(self, player, training_iters=1):
        for i in range(training_iters):
            if player == "white":
                training_branches = wrepertoire.get_all_branches()
            else:
                training_branches = brepertoire.get_all_branches()
            for branch in training_branches:
                game = Game(player, branch)
                game.run_game()

main = Main("white")