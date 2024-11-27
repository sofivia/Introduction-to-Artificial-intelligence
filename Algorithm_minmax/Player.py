from enum import Enum

class Sign(Enum):
    sign_X = 'X'
    sign_O = 'O'
    empty_sign = ' '

class Player:
    def __init__(self, sign: Sign):
        self.sign = sign
