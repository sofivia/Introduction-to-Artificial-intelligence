import random
from Algorithm_minmax.State import State

class Game:
    def __init__(self, players=list, depth=int):
        self.state = State()
        self.players = players
        self.player_index = 0
        self.depth = depth

    def switch_player(self):
        self.player_index = 1 - self.player_index

    def minmax(self, state, depth, maxmizing):

        if state.game_over() or depth == self.depth:
            if state.winner == 'X':
                return 1, None
            elif state.winner == 'O':
                return -1, None
            else:
                return 0, None

        empty_cells = state.empty_cells()

        if depth == 0:
            return 0, random.choice(empty_cells)

        if maxmizing:
            evaluation = float('-inf')
        else:
            evaluation = float('inf')

        next_move = None

        for move in empty_cells:
            x, y = move
            sign = 'X' if maxmizing else 'O'
            state.move(x, y, sign)
            curr_evaluation, _ = self.minmax(state, depth + 1, not maxmizing)
            state.board[x][y] = ' '

            if maxmizing:
                if curr_evaluation > evaluation:
                    evaluation = curr_evaluation
                    next_move = move
            else:
                if curr_evaluation < evaluation:
                    evaluation = curr_evaluation
                    next_move = move

        return evaluation, next_move

    def game(self):
        while not self.state.game_over():
            player = self.players[self.player_index]
            self.state.print_board()
            print('\n')

            _, move = self.minmax(self.state, 0, self.player_index == 0)
            self.state.move(move[0], move[1], player.sign)

            if self.state.game_over():
                self.state.print_board()
                print('\n')
                if self.state.winner == 'Tie':
                    print("Tie!")
                else:
                    print(f"{player.sign} won!")
                return

            self.switch_player()