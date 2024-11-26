from enum import Enum

class Sign(Enum):
    sign_X = 'X'
    sign_O = 'O'
    empty_sign = ' '

class Player:
    def __init__(self, sign=Sign):
        self.sign = sign
        self.active = False

    def make_move(self, state, x, y):
        state.move(x, y, self.sign)

    def switch_player(self, players):
        self.active = False
        next_player = 1 - players.index(self)
        players[next_player].active = True