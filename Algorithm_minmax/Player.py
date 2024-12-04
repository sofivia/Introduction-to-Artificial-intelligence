from enum import Enum
import operator 
from dataclasses import dataclass
from typing import Callable

class Sign(Enum):
    sign_X = 'X'
    sign_O = 'O'
    empty_sign = ' '

@dataclass
class PlayerMoveInfo:
    initial_score: float
    sign: Sign
    comp_op: Callable[[float, float], bool]

def get_player_move_info(is_maximizing: bool) -> PlayerMoveInfo:
    if is_maximizing:
        return PlayerMoveInfo(float('-inf'), Sign.sign_X, operator.ge)
    return PlayerMoveInfo(float('inf'), Sign.sign_O, operator.le)

class Player:
    def __init__(self, sign: Sign, depth):
        self.sign = sign
        self.active = False
        self.depth = depth 

    def move(self, state, depth, maximizing, max_depth):
        return self.minmax(state, depth, maximizing, max_depth)

    def minmax(self, state, depth, maximizing, max_depth):
        if state.game_over() or depth == max_depth:
            return self.evaluate(state), None

        empty_cells = state.empty_cells()
        next_move = None

        def best_move(player_move_info, curr_best_move):
            for x, y in empty_cells:
                state.move(x, y, player_move_info.sign)
                value, _ = self.minmax(state, depth + 1, not maximizing, max_depth)
                state.board[x][y] = Sign.empty_sign

                if player_move_info.comp_op(value, player_move_info.initial_score):
                    player_move_info.initial_score = value
                    curr_best_move[0] = (x, y)
            return player_move_info.initial_score

        curr_best_move = [None]

        player_move_info = get_player_move_info(maximizing)
        evaluation = best_move(player_move_info, curr_best_move)

        next_move = curr_best_move[0]

        return evaluation, next_move

    def evaluate(self, state):
        if state.winner == Sign.sign_X:
            return 10
        elif state.winner == Sign.sign_O:
            return -10
        else:
            score = 0
            for row in state.board:
                score += self.evaluate_line(row)
            for col in range(3):
                score += self.evaluate_line([state.board[x][col] for x in range(3)])
            score += self.evaluate_line([state.board[i][i] for i in range(3)])
            score += self.evaluate_line([state.board[i][2 - i] for i in range(3)])
            return score

    def evaluate_line(self, line):
        if line.count(Sign.sign_X) == 3:
            return 10
        elif line.count(Sign.sign_O) == 3:
            return -10
        elif line.count(Sign.sign_X) == 2 and line.count(Sign.empty_sign) == 1:
            return 5
        elif line.count(Sign.sign_O) == 2 and line.count(Sign.empty_sign) == 1:
            return -5
        else:
            return 0
