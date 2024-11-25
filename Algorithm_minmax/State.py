class State:
    def __init__(self):
        self.board = []
        for _ in range(0, 3):
            self.board.append([' '] * 3)

        self.winner = None

    def print_board(self):
        for row in self.board:
            print(' | '.join(row))
            print("----------")

    def move(self, x, y, sign):
        if self.board[x][y] == ' ':
            self.board[x][y] = sign

    def empty_cells(self):
        empty_cells = []
        for x in range(0, 3):
            for y in range(0, 3):
                if self.board[x][y] == ' ':
                    empty_cells.append((x, y))
        return empty_cells

    def game_over(self):
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != ' ':
            self.winner = self.board[0][0]
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != ' ':
            self.winner = self.board[0][2]
            return True
        
        for x in range(0, 3):
            if self.board[x][0] == self.board[x][1] == self.board[x][2] != ' ':
                self.winner = self.board[x][0]
                return True
        for y in range(3):
            if self.board[0][y] == self.board[1][y] == self.board[2][y] != ' ':
                self.winner = self.board[0][y]
                return True

        for el in self.board:
            if ' ' in el:
                return False
        
        self.winner = 'Tie'
        return True