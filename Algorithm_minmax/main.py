from Player import Player, Sign
from Game import Game

if __name__ == "__main__":
    player1 = Player(Sign.sign_X, depth=1) 
    player2 = Player(Sign.sign_O, depth=1) 

    game = Game([player1, player2])
    game.play()
