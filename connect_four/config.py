from dataclasses import dataclass

EMPTY = 0
PLAYER_1 = 1
PLAYER_2 = 2


@dataclass
class GameConfig:
    rows: int = 6
    cols: int = 7
    connect_n: int = 4

    def validate(self):
        if not 4 <= self.rows <= 12 or not 4 <= self.cols <= 14:
            raise ValueError("Choose 4-12 rows and 4-14 columns.")
        if not 3 <= self.connect_n <= max(self.rows, self.cols):
            raise ValueError("Choose a winning length that fits the board.")
