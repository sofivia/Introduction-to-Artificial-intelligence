from enum import Enum

class Sign(Enum):
    sign_X = 'X'
    sign_O = 'O'
    empty_sign = ' '

class Player:
    def __init__(self, sign: Sign):
        self.sign = sign
        self.active = False

    def minmax(self, state, depth, maximizing, max_depth):
        if state.game_over() or depth == max_depth:
            return self.evaluate(state), None

        empty_cells = state.empty_cells()
        next_move = None

        def eval_best_move(evaluation, compare_function, sign, maximizing, next_move_container):
            for x, y in empty_cells:
                state.move(x, y, sign)
                value, _ = self.minmax(state, depth + 1, not maximizing, max_depth)
                state.board[x][y] = Sign.empty_sign

                if compare_function(value, evaluation):
                    evaluation = value
                    next_move_container[0] = (x, y)
            return evaluation

        def greater(value, evaluation):
            return value > evaluation

        def less(value, evaluation):
            return value < evaluation

        next_move_container = [None]

        if maximizing:
            evaluation = float('-inf')
            evaluation = eval_best_move(evaluation, greater, Sign.sign_X, maximizing, next_move_container)
        else:
            evaluation = float('inf')
            evaluation = eval_best_move(evaluation, less, Sign.sign_O, maximizing, next_move_container)

        next_move = next_move_container[0]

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
