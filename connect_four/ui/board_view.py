import tkinter as tk
from typing import Optional, Tuple

from ..board import BoardModel


class BoardCanvas(tk.Canvas):

    BOARD_BLUE = "#2456B0"
    SLOT_EMPTY = "#F5F5F5"

    def _compute_geometry(self) -> None:
        width = self.winfo_width()
        height = self.winfo_height()
        cell_width = width / self.board.cols
        cell_height = (height - 24) / (self.board.rows + 1)
        self.cell_size = max(1, min(cell_width, cell_height))
        self.board_origin = (
            (width - self.board.cols * self.cell_size) / 2,
            (height - 24 - (self.board.rows - 1) * self.cell_size) / 2,
        )

    def draw(
        self, board: BoardModel, hover_col: Optional[int],
        anim_piece: Optional[Tuple[int, float, int]],
    ) -> None:
        self.board = board
        self.delete("all")
        self._compute_geometry()
        ox, oy = self.board_origin
        size = self.cell_size
        bottom = oy + self.board.rows * size
        self.create_rectangle(
            ox, oy, ox + self.board.cols * size, bottom,
            fill=self.BOARD_BLUE, outline="",
        )
        for col in range(self.board.cols):
            x = ox + (col + 0.5) * size
            self.create_text(
                x, bottom + 12, text=str(col + 1), fill="#333333"
            )
            for row in range(self.board.rows):
                player = self.board.grid[row][col]
                color = (
                    board.config.player_color(player)
                    if player else self.SLOT_EMPTY
                )
                self._draw_disc(
                    col, row, color, (row, col) in self.board.winning_cells
                )

        if anim_piece is not None:
            col, row, player = anim_piece
            self._draw_disc(col, row, board.config.player_color(player))
        elif hover_col is not None and board.is_valid_move(hover_col):
            color = board.config.player_color(self.board.current_player)
            self._draw_disc(hover_col, -1, color)
            row = self.board.get_next_open_row(hover_col)
            self._draw_disc(hover_col, row, "", outline=color)

    def _draw_disc(
        self, col: int, row: float, color: str, winning: bool = False,
        outline: str = "",
    ) -> None:
        ox, oy = self.board_origin
        x = ox + (col + 0.5) * self.cell_size
        y = oy + (row + 0.5) * self.cell_size
        radius = self.cell_size * 0.39
        self.create_oval(
            x - radius, y - radius, x + radius, y + radius,
            fill=color, outline="white" if winning else outline,
            width=4 if winning else 2,
        )

    def column_at(self, x_coord: float) -> Optional[int]:
        origin_x, _ = self.board_origin
        if self.cell_size <= 0:
            return None
        col = int((x_coord - origin_x) // self.cell_size)
        return col if 0 <= col < self.board.cols else None
