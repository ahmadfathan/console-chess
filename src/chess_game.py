from src.chess_board import ChessBoard
from src.movement_validator import MovementValidator
from src.movement import Movement
from src.role import Role

class ChessGame:
    def __init__(self, board: ChessBoard, movement_validator: MovementValidator):
        self.__board = board
        self.__movement_validtor = movement_validator
        self.__winner = None
        self.__is_game_over = False

    def execute_command(self, command: str, role: Role,  print_board = False) -> bool:

        movement = Movement.from_string(command)

        is_valid, message = self.__movement_validtor.validate(self.__board, movement, role)

        if not is_valid: 
            raise Exception(f"invalid movement: {message}")
    
        self.__board.move(movement)

        if print_board:
            self.__board.print_board()
        
        captured_king = self.__board.captured_king()
        if not captured_king is None:
            self.__winner = Role.WHITE if captured_king.role() == Role.BLACK else Role.BLACK
            self.__is_game_over = True

        return True
        
    def print_board(self):
        self.__board.print_board()
    
    def start(self):
        self.__is_game_over = False
        self.print_board()
        self.__turn_count = 0
        while not self.__is_game_over:
            role = Role.WHITE if self.__turn_count % 2 == 0 else Role.BLACK

            command = input(f'Enter movement [from] [to], eg. \'A2 A3\' [{role.value} turn]: ')
            try:
                self.execute_command(command.strip(), role, True)
                self.__turn_count += 1 
            except Exception as e:
                print(e)

        if self.__is_game_over:
            print(f"{self.__winner.value} is won!")
    
    def winner(self):
        return self.__winner
    
    def is_game_over(self):
        return self.__is_game_over