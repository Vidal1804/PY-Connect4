from .config import EMPTY, PLAYER_1, PLAYER_2


class BoardModel:
    def __init__(self, config):
        config.validate()
        self.config = config
        self.rows = config.rows
        self.cols = config.cols
        self.connect_n = config.connect_n
        self.grid = [[EMPTY] * self.cols for _ in range(self.rows)]
        self.current_player = PLAYER_1
        self.winner = None
        self.winning_cells = []

    def is_valid_move(self, col):
        return (
            self.winner is None
            and 0 <= col < self.cols
            and self.grid[0][col] == EMPTY
        )

    def get_valid_moves(self):
        return [col for col in range(self.cols) if self.is_valid_move(col)]

    def get_next_open_row(self, col):
        if self.is_valid_move(col):
            for row in range(self.rows - 1, -1, -1):
                if self.grid[row][col] == EMPTY:
                    return row
        return None

    def drop_piece(self, col):
        row = self.get_next_open_row(col)
        if row is None:
            return None
        player = self.current_player
        self.grid[row][col] = player
        self.winning_cells = self.check_win_from(row, col, player)
        if self.winning_cells:
            self.winner = player
        elif EMPTY not in self.grid[0]:
            self.winner = 0
        else:
            self.current_player = PLAYER_2 if player == PLAYER_1 else PLAYER_1
        return row, col

    def check_win_from(self, row, col, player):
        for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
            line = [(row, col)]
            for direction in (-1, 1):
                r = row + dr * direction
                c = col + dc * direction
                while (
                    0 <= r < self.rows
                    and 0 <= c < self.cols
                    and self.grid[r][c] == player
                ):
                    line.append((r, c))
                    r += dr * direction
                    c += dc * direction
            if len(line) >= self.connect_n:
                return sorted(line)
        return []
