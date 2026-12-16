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
    
    def getData(self):
        return {
            "board": self.board,
            "player": self.current_player,
            "finished": self.won
        }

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
        if self.won:
            raise GameWonError("The game has already been won")

        if not (0 <= x < 3 and 0 <= y < 3):
            raise ValueError("Move coordinates must be between 0 and 2")

        if self.board[y][x] != " ":
            return False

        self.board[y][x] = self.current_player
        self.won = self.check_won()
        if not self.won:
            self.current_player = "O" if self.current_player == "X" else "X"

        return True

    # Compatibility aliases for the original API and callers.
    def checkWon(self):
        return self.check_won()

    def getBoard(self):
        return self.get_board()

    def getPlayer(self):
        return self.get_player()

    def getWon(self):
        return self.get_won()

    def doMove(self, x, y):
        return self.make_move(x, y)


game = GameLogic()
game_logic = game


# Module-level compatibility for code that imported the original functions.
board = game.board
currentPlayer = game.current_player
won = game.won


def checkWon():
    return game.check_won()


def getBoard():
    return game.get_board()


def getPlayer():
    return game.get_player()


def getWon():
    return game.get_won()


def doMove(x, y):
    global currentPlayer, won
    result = game.make_move(x, y)
    currentPlayer = game.current_player
    won = game.won
    return result


def reset():
    global board, currentPlayer, won
    game.reset()
    board = game.board
    currentPlayer = game.current_player
    won = game.won