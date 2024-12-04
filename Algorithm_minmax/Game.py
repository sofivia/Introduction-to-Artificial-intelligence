import random
from State import State, print_board, Sign

class Game:
    def __init__(self, players):
        self.state = State(players)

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
                _, move = active_player.move(self.state, 0, active_player.sign == Sign.sign_X, active_player.depth)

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
