import random
from State import State, print_board, Sign

class Game:
    def __init__(self, players, depth=int):
        self.state = State()
        self.players = players
        self.depth = depth
        self.players[0].active = True

    def minmax(self, state, depth, maximizing):
        if state.game_over() or depth == self.depth:
            if state.winner == Sign.sign_X:
                return 1, None
            elif state.winner == Sign.sign_O:
                return -1, None
            else:
                return 0, None

        empty_cells = state.empty_cells()
        if depth == 0:
            return 0, random.choice(empty_cells)

        next_move = None
        if maximizing:
            evaluation = float('-inf')
        else:
            evaluation = float('inf')

        for x, y in empty_cells:
            current_sign = Sign.sign_X if maximizing else Sign.sign_O
            state.move(x, y, current_sign)
            value, _ = self.minmax(state, depth + 1, not maximizing)
            state.board[x][y] = Sign.empty_sign

            if maximizing and value > evaluation:
                evaluation = value
                next_move = (x, y)
            elif not maximizing and value < evaluation:
                evaluation = value
                next_move = (x, y)

        return evaluation, next_move

    def play(self):
        while not self.state.game_over():
            active_player = next(player for player in self.players if player.active)
            print_board(self.state)
            print('\n')

            _, move = self.minmax(self.state, 0, self.players.index(active_player) == 0)
            active_player.make_move(self.state, move[0], move[1])

            if self.state.game_over():
                print_board(self.state)
                print('\n')
                if self.state.winner == 'Tie':
                    print("Tie!")
                else:
                    print(f"{self.state.winner.value} won!")
                return

            active_player.switch_player(self.players)
