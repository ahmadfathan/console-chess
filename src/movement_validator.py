from src.chess_board import ChessBoard
from src.movement import Movement
from src.position import Position
from src.role import Role

class MovementValidator:
    def __init__(self):
        pass

    def __is_inside_board(self, pos: Position):
        if pos.x() < 0 or pos.x() > 7:
            return False
        if pos.y() < 0 or pos.y() > 7:
            return False
        
        return True

    def __populate_horizontal_steps(self, pos: Position, board: ChessBoard, role: Role):
        steps = []
        for i in range(pos.x() + 1, 8):
            new_pos = Position(i, pos.y())
            piece = board.piece_at(new_pos)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(new_pos)
                break
            steps.append(new_pos)

        for i in range(pos.x() - 1, 0, -1):
            new_pos = Position(i, pos.y())
            piece = board.piece_at(new_pos)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(new_pos)
                break
            steps.append(new_pos)
        return steps
    
    def __populate_vertical_steps(self, pos: Position, board: ChessBoard, role: Role):
        steps = []
        for i in range(pos.y() + 1, 8):
            new_pos = Position(pos.x(), i)
            piece = board.piece_at(new_pos)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(new_pos)
                break
            steps.append(new_pos)

        for i in range(pos.y() - 1, 0, -1):
            new_pos = Position(pos.x(), i)
            piece = board.piece_at(new_pos)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(new_pos)
                break
            steps.append(new_pos)
        return steps
    
    def __populate_diagonal_steps(self, pos: Position, board: ChessBoard, role: Role):
        steps = []
        
        # quadrant 1
        dist_x = 7 - pos.x()
        dist_y = pos.y()

        new_pos = pos
        for _ in range (min(dist_x, dist_y)):
            new_pos = new_pos.translated(1, -1)
            piece = board.piece_at(new_pos)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(new_pos)
                break
            steps.append(new_pos)
        
        # quadrant 2
        dist_x = pos.x()
        dist_y = pos.y()

        new_pos = pos
        for _ in range (min(dist_x, dist_y)):
            new_pos = new_pos.translated(-1, -1)
            piece = board.piece_at(new_pos)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(new_pos)
                break
            steps.append(new_pos)

        # quadrant 3
        dist_x = pos.x()
        dist_y = 7 - pos.y()

        new_pos = pos
        for _ in range (min(dist_x, dist_y)):
            new_pos = new_pos.translated(-1, 1)
            piece = board.piece_at(new_pos)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(new_pos)
                break
            steps.append(new_pos)

        # quadrant 4
        dist_x = 7 - pos.x()
        dist_y = 7 - pos.y()

        new_pos = pos
        for _ in range (min(dist_x, dist_y)):
            new_pos = new_pos.translated(1, 1)
            piece = board.piece_at(new_pos)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(new_pos)
                break
            steps.append(new_pos)

        return steps
    
    def __populate_l_steps(self, pos: Position, board: ChessBoard, role: Role):
        steps = []
        temp_steps = [
            # quadrant 1
            pos.translated(2, -1),
            pos.translated(1, -2),
            # quadrant 2
            pos.translated(-2, -1),
            pos.translated(-1, -2),
            # quadrant 3
            pos.translated(-2, 1),
            pos.translated(-1, 2),
            # quadrant 4
            pos.translated(2, 1),
            pos.translated(1, 2),
        ]

        for step in temp_steps:
            if not self.__is_inside_board(step):
                continue

            piece = board.piece_at(step)
            if not piece is None:
                if piece.role() != role:
                    # opposite's piece, append to available steps
                    steps.append(step)
                continue
            steps.append(step)

        return steps
    
    def __populate_pawn_steps(self, pos: Position, board: ChessBoard, role: Role):
        steps = []
        if role == Role.WHITE:
            temp_steps = [
                pos.translated(-1, -1),
                pos.translated(0, -1),
                pos.translated(1, -1)
            ]
        else:
            temp_steps = [
                pos.translated(-1, 1),
                pos.translated(0, 1),
                pos.translated(1, 1)
            ]

        for step in temp_steps:
            if not self.__is_inside_board(step):
                continue
            piece = board.piece_at(step)
            if step.x() == pos.x(): 
                if piece is None:  
                    steps.append(step)
            else:
                if not piece is None:
                    if piece.role() != role:  
                        steps.append(step)

        return steps
    
    def __populate_king_steps(self, pos: Position, board: ChessBoard, role: Role):
        steps = []
     
        temp_steps = [
            pos.translated(-1, -1),
            pos.translated(0, -1),
            pos.translated(1, -1),
            pos.translated(-1, 1),
            pos.translated(0, 1),
            pos.translated(1, 1)
        ]

        for step in temp_steps:
            if not self.__is_inside_board(step):
                continue
            
            piece = board.piece_at(step)
            if piece is None:  
                steps.append(step)
            else:
                if piece.role() != role:  
                    steps.append(step)

        return steps

    def validate(self, board: ChessBoard, movement: Movement, role: Role):
        pos0 = movement.move_from()
        pos1 = movement.move_to()

        if pos0 == pos1:
            return False, "no movement"

        moved_piece = board.piece_at(pos0)

        if moved_piece.role() != role:
            return False, 'could not move another role\'s piece' 

        if moved_piece == None:
            return False, 'no piece at the square'
        
        if moved_piece.code() == 'P':
            valid_destinations = [
               *self.__populate_pawn_steps(pos0, board, role),
            ]
        elif moved_piece.code() == 'R':
            valid_destinations = [
                *self.__populate_horizontal_steps(pos0, board, role),
                *self.__populate_vertical_steps(pos0, board, role),
            ]
        elif moved_piece.code() == 'B':
            valid_destinations = [
                *self.__populate_diagonal_steps(pos0, board, role),
            ]
        elif moved_piece.code() == 'Q':
            valid_destinations = [
                *self.__populate_horizontal_steps(pos0, board, role),
                *self.__populate_vertical_steps(pos0, board, role),
                *self.__populate_diagonal_steps(pos0, board, role),
            ]

        elif moved_piece.code() == 'N':
            valid_destinations = [
                *self.__populate_l_steps(pos0, board, role),
            ]

        elif moved_piece.code() == 'K':
            valid_destinations = [
                *self.__populate_king_steps(pos0, board, role),
            ]
            
        if not pos1 in valid_destinations:
            return False, 'piece cannot move that way'

        return True, ''
