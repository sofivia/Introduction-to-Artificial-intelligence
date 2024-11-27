from Player import Player, Sign
from Game import Game

if __name__ == "__main__":
    player1 = Player(Sign.sign_X)
    player2 = Player(Sign.sign_O)

    game = Game([player1, player2], depth=9)
    game.play()
