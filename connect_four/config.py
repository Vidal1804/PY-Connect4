from dataclasses import dataclass

EMPTY = 0
PLAYER_1 = 1
PLAYER_2 = 2


@dataclass
class GameConfig:
    rows: int = 6
    cols: int = 7
    connect_n: int = 4
    p1_color: str = "#E34141"
    p2_color: str = "#FFCC22"
    mode: str = "PvAI"
    ai_difficulty: str = "Easy"

    def player_color(self, player):
        return self.p1_color if player == PLAYER_1 else self.p2_color

    def player_name(self, player):
        if self.mode == "PvAI" and player == PLAYER_2:
            return f"Computer ({self.ai_difficulty})"
        return f"Player {player}"

    def validate(self):
        if not 4 <= self.rows <= 12 or not 4 <= self.cols <= 14:
            raise ValueError("Choose 4-12 rows and 4-14 columns.")
        if not 3 <= self.connect_n <= max(self.rows, self.cols):
            raise ValueError("Choose a winning length that fits the board.")
