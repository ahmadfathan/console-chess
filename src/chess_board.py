from src.movement import Movement
from src.position import Position
from src.piece import Piece
from src.role import Role

class ChessBoard:
    def __init__(self):
        # R - Rook
        # N - Knight
        # B - Bishop
        # Q - Queen
        # K - King
        self.__board = [
            [Piece(p, Role.BLACK) for p in ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']],
            [Piece(p, Role.BLACK) for p in ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P']],
            [None] * 8,
            [None] * 8,
            [None] * 8,
            [None] * 8,            
            [Piece(p, Role.WHITE) for p in ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P']],
            [Piece(p, Role.WHITE) for p in ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']],
        ]
        
        self.__col_names = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
        self.__row_names = ['8', '7', '6', '5', '4', '3', '2', '1']

        self.__captured_pieces: list[Piece] = [] 

    def board_matrix(self):
        return [
            [piece.code() if piece is not None else ' ' for piece in row]
            for row in self.__board
        ]
    
    def piece_at(self, pos: Position) -> Piece | None:
        return self.__board[pos.y()][pos.x()]
    
    def print_board(self):
        n_row = len(self.__board)
        n_col = len(self.__board[0])

        print('  +', end='')
        print('---+' * n_col)

        for y in range (n_row):
            print(f'{self.__row_names[y]} | ', end='')
            for x in range (n_col):
                piece = self.__board[y][x]

                code = '  ' 
                if not piece is None:
                    code = f'{piece.code()}{' ' if piece.role() == Role.WHITE else ':'}'
                
                print(f"{code}|", end=' ')
            print()

            print('  +', end='')
            print('---+' * n_col, end='')
            print()

        print('    ', end='')
        for i in range (n_col):
            print(f"{self.__col_names[i]}  ", end=' ')
        print()
    
    def move(self, movement: Movement):
        pos0 = movement.move_from()
        pos1 = movement.move_to()
        
        x0, y0 = pos0.x(), pos0.y()
        x1, y1 = pos1.x(), pos1.y()

        tmp = self.__board[y0][x0]
        self.__board[y0][x0] = None
        
        if not self.piece_at(pos1) is None:
            # a piece is captured
            self.__captured_pieces.append(self.piece_at(pos1))

        self.__board[y1][x1] = tmp

    def captured_king(self):
        for piece in self.__captured_pieces:
            if piece.code() != 'K': continue

            return piece