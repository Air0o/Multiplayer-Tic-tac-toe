class GameWonError(Exception):
    pass


class GameLogic:
    def __init__(self):
        self.reset()

    def reset(self):
        if hasattr(self, "board"):
            for row in range(3):
                for column in range(3):
                    self.board[row][column] = " "
        else:
            self.board = [
                [" ", " ", " "],
                [" ", " ", " "],
                [" ", " ", " "],
            ]
        self.current_player = "X"
        self.won = False
        self.tied = False

    def check_won(self):
        for row in self.board:
            if row[0] != " " and row[0] == row[1] == row[2]:
                return True

        for column in range(3):
            if (
                self.board[0][column] != " "
                and self.board[0][column]
                == self.board[1][column]
                == self.board[2][column]
            ):
                return True

        if (
            self.board[0][0] != " "
            and self.board[0][0] == self.board[1][1] == self.board[2][2]
        ):
            return True

        if (
            self.board[0][2] != " "
            and self.board[0][2] == self.board[1][1] == self.board[2][0]
        ):
            return True

        return False

    def make_move(self, x, y):
        if self.won or self.tied:
            raise GameWonError("The game has already finished")

        if not (0 <= x < 3 and 0 <= y < 3):
            raise ValueError("Move coordinates must be between 0 and 2")

        if self.board[y][x] != " ":
            return False

        self.board[y][x] = self.current_player
        self.won = self.check_won()
        if not self.won:
            self.tied = all(cell != " " for row in self.board for cell in row)

        if not self.won and not self.tied:
            self.current_player = "O" if self.current_player == "X" else "X"

        return True

    def getBoard(self):
        return self.board

    def getCurrentPlayerSign(self):
        return self.current_player

    def getFinished(self):
        return self.won or self.tied

    def doMove(self, x, y):
        return self.make_move(x, y)