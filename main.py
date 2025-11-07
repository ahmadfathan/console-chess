from src.chess_board import ChessBoard
from src.movement_validator import MovementValidator
from src.chess_game import ChessGame

chess_board = ChessBoard()
movement_validator = MovementValidator()

chess_game = ChessGame(
    board=chess_board,
    movement_validator=movement_validator,
)

chess_game.start()