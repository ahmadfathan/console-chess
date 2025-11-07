import unittest
from src.chess_board import ChessBoard

class TestChessBoard(unittest.TestCase):
    
    def test_board_initialization(self):
        chess_board = ChessBoard()
        expected_board_matrix = [
            ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R'], # Black side
            ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
            ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R'], # White side
        ]
        
        self.assertEqual(chess_board.board_matrix(), expected_board_matrix)

if __name__ == "__main__":
    unittest.main()