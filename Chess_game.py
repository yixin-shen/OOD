class Piece:
    def __init__(self, kind, color):
        self.kind = kind      # "P", "R", "N", "B", "Q", "K"
        self.color = color    # "white" or "black"

    def __repr__(self):
        if self.color == "white":
            return self.kind
        return self.kind.lower()

    def can_move(self, src, dst, board):
        if src == dst:
            return False

        sr, sc = src
        tr, tc = dst

        row_diff = tr - sr
        col_diff = tc - sc

        target = board.get(dst)

        # 不能吃自己的棋子
        if target and target.color == self.color:
            return False

        if self.kind == "P":
            return self.can_pawn_move(src, dst, board)

        if self.kind == "R":
            if sr != tr and sc != tc:
                return False
            return board.path_clear(src, dst)

        if self.kind == "B":
            if abs(row_diff) != abs(col_diff):
                return False
            return board.path_clear(src, dst)

        if self.kind == "Q":
            same_row_or_col = sr == tr or sc == tc
            same_diagonal = abs(row_diff) == abs(col_diff)

            if not same_row_or_col and not same_diagonal:
                return False

            return board.path_clear(src, dst)

        if self.kind == "N":
            return sorted([abs(row_diff), abs(col_diff)]) == [1, 2]

        if self.kind == "K":
            return max(abs(row_diff), abs(col_diff)) == 1

        return False

    def can_pawn_move(self, src, dst, board):
        sr, sc = src
        tr, tc = dst

        row_diff = tr - sr
        col_diff = tc - sc

        target = board.get(dst)

        if self.color == "white":
            direction = 1
            start_row = 1
        else:
            direction = -1
            start_row = 6

        # 往前走一步，目标格必须是空的
        if col_diff == 0 and row_diff == direction and target is None:
            return True

        # 第一次可以走两步，中间和目标都必须是空的
        if col_diff == 0 and sr == start_row and row_diff == 2 * direction:
            middle = (sr + direction, sc)
            if board.get(middle) is None and target is None:
                return True

        # 斜着吃子
        if abs(col_diff) == 1 and row_diff == direction:
            if target is not None and target.color != self.color:
                return True

        return False


class Board:
    def __init__(self):
        self.cells = {}

    def setup(self):
        back_row = ["R", "N", "B", "Q", "K", "B", "N", "R"]

        # white
        for col in range(8):
            self.cells[(0, col)] = Piece(back_row[col], "white")
            self.cells[(1, col)] = Piece("P", "white")

        # black
        for col in range(8):
            self.cells[(7, col)] = Piece(back_row[col], "black")
            self.cells[(6, col)] = Piece("P", "black")

    def get(self, pos):
        return self.cells.get(pos)

    def in_bounds(self, pos):
        if pos is None:
            return False

        row, col = pos
        return 0 <= row < 8 and 0 <= col < 8

    def move_piece(self, src, dst):
        piece = self.cells[src]
        captured = self.cells.get(dst)

        self.cells[dst] = piece
        del self.cells[src]

        return captured

    def path_clear(self, src, dst):
        sr, sc = src
        tr, tc = dst

        step_r = self.get_step(tr - sr)
        step_c = self.get_step(tc - sc)

        r = sr + step_r
        c = sc + step_c

        while (r, c) != (tr, tc):
            if self.get((r, c)) is not None:
                return False

            r += step_r
            c += step_c

        return True

    def get_step(self, diff):
        if diff > 0:
            return 1
        if diff < 0:
            return -1
        return 0

    def print_board(self):
        for row in range(7, -1, -1):
            line = [str(row + 1)]

            for col in range(8):
                piece = self.get((row, col))
                if piece:
                    line.append(str(piece))
                else:
                    line.append(".")

            print(" ".join(line))

        print("  a b c d e f g h")


class ChessGame:
    def __init__(self):
        self.board = Board()
        self.board.setup()

        self.turn = "white"
        self.status = "playing"
        self.winner = None
        self.history = []

    def parse_pos(self, text):
        if len(text) != 2:
            return None

        col = ord(text[0].lower()) - ord("a")
        row = int(text[1]) - 1

        return (row, col)

    def move(self, start, end):
        if self.status != "playing":
            return False

        src = self.parse_pos(start)
        dst = self.parse_pos(end)

        if not self.board.in_bounds(src) or not self.board.in_bounds(dst):
            return False

        piece = self.board.get(src)

        if piece is None:
            return False

        if piece.color != self.turn:
            return False

        if not piece.can_move(src, dst, self.board):
            return False

        captured = self.board.move_piece(src, dst)

        self.history.append((start, end))

        # 简化版：如果 king 被吃掉，游戏结束
        # 真实 chess 里是 checkmate，不是直接吃 king
        if captured and captured.kind == "K":
            self.status = "game_over"
            self.winner = piece.color
        else:
            self.switch_turn()

        return True

    def switch_turn(self):
        if self.turn == "white":
            self.turn = "black"
        else:
            self.turn = "white"

game = ChessGame()

game.board.print_board()

print(game.move("e2", "e4"))  # white pawn moves two steps, True
print(game.move("e7", "e5"))  # black pawn moves two steps, True
print(game.move("g1", "f3"))  # white knight moves, True
print(game.move("b8", "c6"))  # black knight moves, True

print(game.move("e4", "e5"))  # False, white pawn cannot move forward into occupied square

print(game.move("f1", "b5"))  # white bishop moves, True

game.board.print_board()

print("Current turn:", game.turn)
print("Game status:", game.status)
print("Winner:", game.winner)
print("History:", game.history)