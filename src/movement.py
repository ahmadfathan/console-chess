from src.position import Position

class Movement:
    def __init__(self, move_from: Position, move_to: Position):
        self.__from = move_from
        self.__to = move_to
    
    def from_string(input: str):
        args = input.split(' ')
        [move_from, move_to] = args

        [col1, row1] =  move_from
        [col2, row2] =  move_to

        cols = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        rows = ['8', '7', '6', '5', '4', '3', '2', '1']

        x0 = cols.index(col1)
        x1 = cols.index(col2)

        y0 = rows.index(row1)
        y1 = rows.index(row2)

        return Movement(
            Position(x0, y0), 
            Position(x1, y1),
        )
    
    def move_from(self) -> Position:
        return self.__from
    
    def move_to(self) -> Position:
        return self.__to