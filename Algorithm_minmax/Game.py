import random
from State import State, print_board, Sign

class Game:
    def __init__(self, players, depth=int):
        self.state = State(players)
        self.depth = depth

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

    def minmax(self, state, depth, maximizing):
        if state.game_over() or depth == self.depth:
            return self.evaluate(state), None

        empty_cells = state.empty_cells()
        next_move = None

        if maximizing:
            evaluation = float('-inf')
            for x, y in empty_cells:
                state.move(x, y, Sign.sign_X)
                value, _ = self.minmax(state, depth + 1, False)
                state.board[x][y] = Sign.empty_sign

                if value > evaluation:
                    evaluation = value
                    next_move = (x, y)
        else:
            evaluation = float('inf')
            for x, y in empty_cells:
                state.move(x, y, Sign.sign_O)
                value, _ = self.minmax(state, depth + 1, True)
                state.board[x][y] = Sign.empty_sign

                if value < evaluation:
                    evaluation = value
                    next_move = (x, y)

        return evaluation, next_move

    def play(self):
        first_move = True
        while not self.state.game_over():
            print_board(self.state)
            print('\n')

            if first_move:
                move = random.choice(self.state.empty_cells()) 
                first_move = False 
            else:
                active_player = next(player for player in self.state.players if player.active)
                _, move = self.minmax(self.state, 0, active_player.sign == Sign.sign_X)

            self.state.move(move[0], move[1])

            if self.state.game_over():
                print_board(self.state)
                print('\n')
                if self.state.winner == 'Tie':
                    print("Tie!")
                else:
                    print(f"{self.state.winner.value} won!")
                return

            self.state.switch_player()
