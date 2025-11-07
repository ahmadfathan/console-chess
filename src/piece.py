from src.role import Role

class Piece:
    def __init__(self, code: str, role: Role):
        self.__code = code
        self.__role = role
    
    def code(self):
        return self.__code
    
    def role(self):
        return self.__role
    
    def __repr__(self):
        return f'{self.__role.value} {self.__code}'
