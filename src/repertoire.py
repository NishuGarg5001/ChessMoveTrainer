import random
import chess # type: ignore

class Node:
    def __init__(self, move, fen="", name=None, move_number=0):
        self.move = move  # The move represented by this node
        self.name = name  # The name of the opening or variation
        self.move_number = move_number  # The move number (depth)
        self.fen = fen
        self.children = []  # List of child nodes (subsequent moves)

    def add_child(self, child_move, fen="", name=None):
        """Add a child node with the given move, fen, optional name, and move number."""
        child_node = Node(child_move, fen, name, self.move_number + 1)
        self.children.append(child_node)
        return child_node

    def __repr__(self):
        return (f"Node(move={self.move}, name={self.name}, "
                f"fen={self.fen}, move_number={self.move_number})")
    
class Repertoire:
    def __init__(self, color):
        self.root = Node("Start", fen=chess.Board().fen())  # Starting point
        self.color = color

    def add_move(self, move_sequence, name=None):
        """Add a sequence of moves to the repertoire with an optional name, fen,
        and update the move number for each node."""
        current_node = self.root
        board = chess.Board(current_node.fen)
        for i, move in enumerate(move_sequence):
            chess_move = board.push_san(move)
            new_fen = board.fen()

            found = False
            for child in current_node.children:
                if child.move == move:
                    current_node = child
                    found = True
                    break
            if not found:
                if i == len(move_sequence) - 1:
                    current_node = current_node.add_child(move, new_fen, name)
                else:
                    current_node = current_node.add_child(move, new_fen)

    def display(self, node=None, depth=0):
        """Display the repertoire in a tree format."""
        if node is None:
            node = self.root
        
        for child in node.children:
            name_info = f" ({child.name})" if child.name else ""
            print("  " * depth + f"{child.move_number}).{child.move}{name_info}")
            self.display(child, depth + 1)

    def get_random_branch(self):
        """Return a random branch from the repertoire."""
        branches = self._get_all_branches()
        random_branch = random.choice(branches) if branches else []
        random_branch = random_branch[1:] if random_branch != [] else []
        return random_branch
    
    def get_all_branches(self):
        """Return a list of all branches in the repertoire."""
        branches = []
        self._gather_branches(self.root, [], branches)
        branches = [branch[1:] for branch in branches]
        return branches
    
    def iterate_positions(self):
        """Yield each node in the repertoire using depth-first traversal."""
        def traverse(node):
            yield node  # Yield the current node
            for child in node.children:
                yield from traverse(child)  # Recursively traverse children

        yield from traverse(self.root)

    def _gather_branches(self, node, current_branch, branches):
            """Helper function to gather branches recursively."""
            current_branch.append(node.move)
            if not node.children:  # If this node has no children, it's a leaf
                branches.append(current_branch[:])  # Add a copy of the current branch
            else:
                for child in node.children:
                    self._gather_branches(child, current_branch, branches)
            current_branch.pop()  # Remove the last move when backtracking
        
wrepertoire = Repertoire("White")
brepertoire = Repertoire("Black")

#White repertoire
#1
#wrepertoire.add_move(["e4"], "King's Pawn Opening")
#2
#wrepertoire.add_move(["e4", "e5"], "Open Game")
#wrepertoire.add_move(["e4", "c5"], "Sicilian Defense")
#3
#wrepertoire.add_move(["e4", "e5", "Nf3"], "King's Knight Opening")
#wrepertoire.add_move(["e4", "c5", "Nf3"], "Open Sicilian")
#4
#wrepertoire.add_move(["e4", "e5", "Nf3", "Nc6"])
#wrepertoire.add_move(["e4", "e5", "Nf3", "d6"], "Philidor Defence")
#wrepertoire.add_move(["e4", "e5", "Nf3", "Nc6", "Bc4"], "Italian")

#Black repertoire
#1
#brepertoire.add_move(["e4"], "King's Pawn Opening")
#2
#brepertoire.add_move(["e4", "c6"], "Caro-Kann Defence")
#3
#brepertoire.add_move(["e4", "c6", "d4"], "Main Line")
#brepertoire.add_move(["e4", "c6", "Nf3"])
#4
#brepertoire.add_move(["e4", "c6", "d4", "d5"])
#brepertoire.add_move(["e4", "c6", "Nf3", "d5"])
#5
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5"], "Advance Variation")
#brepertoire.add_move(["e4", "c6", "d4", "d5", "exd5"], "Exchange Variation")
#brepertoire.add_move(["e4", "c6", "d4", "d5", "Nc3"], "Classical Variation")
#6
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "Bf5"], "Main Line")
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5"], "Botvinnik-Carls Defence")
#brepertoire.add_move(["e4", "c6", "d4", "d5", "exd5", "cxd5"], "Main Line")
#brepertoire.add_move(["e4", "c6", "d4", "d5", "Nc3", "dxe4"], "Main Line")
#brepertoire.add_move(["e4", "c6", "d4", "d5", "Nc3", "a6"])
#7
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "c3"], "Main Line")
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "Nf3"])
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "Bb5"])
#brepertoire.add_move(["e4", "c6", "d4", "d5", "exd5", "cxd5", "Nf3"])
#8
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "c3", "Nc6"])
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "Nf3", "cxd4"])
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "Bb5", "Bd7"])
#brepertoire.add_move(["e4", "c6", "d4", "d5", "exd5", "cxd5", "Nf3", "Nc6"])
#9
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "c3", "Nc6", "Bb5"])
#brepertoire.add_move(["e4", "c6", "d4", "d5", "exd5", "cxd5", "Nf3", "Nc6", "Bb5"])
#10
#brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "c3", "Nc6", "Bb5", "Qa5"])
#brepertoire.add_move(["e4", "c6", "d4", "d5", "exd5", "cxd5", "Nf3", "Nc6", "Bb5", "Qa5+"])
#11
#brepertoire.add_move(["e4", "c6", "d4", "d5", "exd5", "cxd5", "Nf3", "Nc6", "Bb5", "Qa5+", "Nc3"])
#12
brepertoire.add_move(["e4", "c6", "d4", "d5", "Nc3", "dxe4", "Nxe4", "Nf6", "Nxf6+", "exf6", "c3", "Bd6"])
brepertoire.add_move(["e4", "c6", "d4", "d5", "Nc3", "a6", "Bd3", "dxe4", "Nxe4", "Nf6", "Nxf6", "exf6"])
brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "Bf5", "Nf3", "e6", "Be2", "c5", "Be3", "Qb6"])
brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "Nf3", "cxd4", "Nxd4", "Nc6", "Nxc6", "bxc6"])
brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "c3", "Nc6", "Nf3", "cxd4", "cxd4", "Bg4"])
brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "c3", "Nc6", "Bb5", "Qa5", "Bxc6", "bxc6"])
brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "Bb5", "Bd7", "Bxd7", "Qxd7", "c3", "cxd4"])
brepertoire.add_move(["e4", "c6", "d4", "d5", "e5", "c5", "f4", "cxd4", "Nf3", "Bg4", "Bb5+", "Nc6"])
brepertoire.add_move(["e4", "c6", "d4", "d5", "exd5", "cxd5", "Nf3", "Nc6", "Bb5", "Qa5+", "Nc3", "Bg4"])
brepertoire.add_move(["e4", "c6", "Nf3", "d5", "exd5", "cxd5", "d4", "Nc6", "Nc3", "a6", "Bf4", "Bf5"])
brepertoire.add_move(["e4", "c6", "Nf3", "d5", "exd5", "cxd5", "d4", "Nc6", "Nc3", "a6", "h3", "Bf5"])
brepertoire.add_move(["e4", "c6", "Nf3", "d5", "exd5", "cxd5", "d4", "Nc6", "Nc3", "a6", "Be2", "Bf5"])
brepertoire.add_move(["e4", "c6", "Nf3", "d5", "exd5", "cxd5", "d4", "Nc6", "Nc3", "a6", "Bd3", "Bg4"])
brepertoire.add_move(["e4", "c6", "Nf3", "d5", "exd5", "cxd5", "d4", "Nc6", "Bb5", "Qa5+", "Nc3", "Bg4"])
brepertoire.add_move(["e4", "c6", "f4", "d5", "e5", "Bf5", "d4", "e6", "Nf3", "c5", "Bb5+", "Nc6"])
brepertoire.add_move(["e4", "c6", "f4", "d5", "e5", "Bf5", "d4", "e6", "Nf3", "c5", "Nc3", "Nc6"])
brepertoire.add_move(["e4", "c6", "f4", "d5", "e5", "Bf5", "Nf3", "e6", "d4", "c5", "Bb5+", "Nc6"])
brepertoire.add_move(["e4", "c6", "f4", "d5", "e5", "Bf5", "Nf3", "e6", "d4", "c5", "Nc3", "Nc6"])

#brepertoire.display()
