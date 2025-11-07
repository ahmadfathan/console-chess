class Position:
    def __init__(self, x: int, y: int):
        self.__x = x
        self.__y = y
    def __eq__(self, value):
        return value.x() == self.__x and value.y() == self.__y
    def x(self):
        return self.__x
    def y(self):
        return self.__y
    def translated(self, x: int, y: int):
        return Position(self.__x + x, self.__y + y)
    def __str__(self):
        return f'({self.__x}, {self.__y})'
    
    def __repr__(self):
        return f'({self.__x}, {self.__y})'