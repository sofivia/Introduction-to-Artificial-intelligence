from class_Player import Player
from class_Game import Game


if __name__ == "__main__":
    player1 = Player('X')
    player2 = Player('O')

    game = Game([player1, player2], depth=5)
    game.game()
