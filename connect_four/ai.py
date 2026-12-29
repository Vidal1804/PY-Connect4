import random
from copy import deepcopy

from .config import PLAYER_1, PLAYER_2


class AIEngine:
    @staticmethod
    def choose_move(board, difficulty):
        moves = board.get_valid_moves()
        if not moves:
            return None

        if difficulty == "Medium":
            player = board.current_player
            opponent = PLAYER_1 if player == PLAYER_2 else PLAYER_2
            for side in (player, opponent):
                for col in moves:
                    trial = deepcopy(board)
                    trial.current_player = side
                    trial.drop_piece(col)
                    if trial.winner == side:
                        return col

        return random.choice(moves)
