import unittest
from src.chess_board import ChessBoard
from src.chess_game import ChessGame
from src.movement_validator import MovementValidator
from src.role import Role

class TestChessGame(unittest.TestCase):
    
    def test_win_condition(self):
        chess_board = ChessBoard()
        movement_validator = MovementValidator()
        chess_game = ChessGame(chess_board, movement_validator)
        
        commands = [
            'C2 C3', 'F7 F6', 'E2 E3', 'B7 B6', 'D1 H5', 'H7 H6', 'H5 E8'
        ]
        for turn_count, command in enumerate(commands):
            role = Role.WHITE if turn_count % 2 == 0 else Role.BLACK
            chess_game.execute_command(command, role)
        
        # uncomment if you want to see the final board 
        # chess_game.print_board()
         
        self.assertTrue(chess_game.is_game_over())
        self.assertEqual(chess_game.winner(), Role.WHITE)
    def test_valid_moves_pawn(self):
        chess_board = ChessBoard()
        movement_validator = MovementValidator()
        chess_game = ChessGame(chess_board, movement_validator)
        success = chess_game.execute_command('A2 A3', Role.WHITE)

        self.assertTrue(success)
    def test_invalid_moves_pawn(self):
        with self.assertRaises(Exception):
            chess_board = ChessBoard()
            movement_validator = MovementValidator()
            chess_game = ChessGame(chess_board, movement_validator)
            chess_game.execute_command('A2 B3', Role.WHITE)

    def test_valid_moves_knight(self):
        chess_board = ChessBoard()
        movement_validator = MovementValidator()
        chess_game = ChessGame(chess_board, movement_validator)
        success = chess_game.execute_command('B1 A3', Role.WHITE)

        self.assertTrue(success)
    def test_invalid_moves_knight(self):
        with self.assertRaises(Exception):
            chess_board = ChessBoard()
            movement_validator = MovementValidator()
            chess_game = ChessGame(chess_board, movement_validator)
            chess_game.execute_command('B1 B3', Role.WHITE)

if __name__ == "__main__":
    unittest.main()
