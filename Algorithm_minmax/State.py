from Player import Sign

class State:
    def __init__(self, players):
        self.board = []
        for _ in range(0, 3):
            self.board.append([Sign.empty_sign] * 3)

        self.players = players
        self.players[0].active = True
        self.winner = None

    def move(self, x, y, sign=None):
        if sign is None:
            active_player = next(player for player in self.players if player.active)
            sign = active_player.sign
    
        self.board[x][y] = sign

    def empty_cells(self):
        empty_cells = []
        for x in range(0, 3):
            for y in range(0, 3):
                if self.board[x][y] == Sign.empty_sign:
                    empty_cells.append((x, y))
        return empty_cells

    def check_rows(self):
        for row in self.board:
            if row[0] == row[1] == row[2] != Sign.empty_sign:
                self.winner = row[0]
                return True
        return False

    def check_columns(self):
        for y in range(3):
            if self.board[0][y] == self.board[1][y] == self.board[2][y] != Sign.empty_sign:
                self.winner = self.board[0][y]
                return True
        return False

    def check_diagonals(self):
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != Sign.empty_sign:
            self.winner = self.board[0][0]
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != Sign.empty_sign:
            self.winner = self.board[0][2]
            return True
        return False

    def game_over(self) -> bool:
        if self.check_rows() or self.check_columns() or self.check_diagonals():
            return True

        for el in self.board:
            if Sign.empty_sign in el:
                return False
        
        self.winner = 'Tie'
        return True

    def switch_player(self):
        active_player = next(player for player in self.players if player.active)
        active_player.active = False
        next_player = 1 - self.players.index(active_player)
        self.players[next_player].active = True


def print_board(state):
    for row in state.board:
        print(' | '.join(cell.value for cell in row))
        print("----------")