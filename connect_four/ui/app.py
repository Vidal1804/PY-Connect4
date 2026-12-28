from tkinter import ttk

from ..board import BoardModel
from ..config import GameConfig
from .board_view import BoardCanvas
from .dialogs import ConfigDialog


class ConnectFourGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect Four")
        self.root.minsize(420, 360)
        self.config = GameConfig()
        self.anim_piece = None
        self.hover_col = None
        controls = ttk.Frame(root, padding=8)
        controls.pack(fill="x")
        ttk.Button(controls, text="New game", command=self.new_game).pack(
            side="left"
        )
        ttk.Button(controls, text="Settings", command=self.settings).pack(
            side="left", padx=6
        )
        self.status = ttk.Label(controls)
        self.status.pack(side="right")
        self.canvas = BoardCanvas(
            root, width=560, height=520, highlightthickness=0, cursor="hand2"
        )
        self.canvas.pack(fill="both", expand=True, padx=8, pady=4)
        self.canvas.bind("<Configure>", lambda event: self.draw())
        self.canvas.bind("<Motion>", self.hover)
        self.canvas.bind("<Leave>", self.hover)
        self.canvas.bind("<Button-1>", self.click)
        self.new_game()

    def new_game(self):
        if self.anim_piece is not None:
            return
        self.board = BoardModel(self.config)
        self.hover_col = None
        self.refresh()

    def settings(self):
        if self.anim_piece is not None:
            return
        dialog = ConfigDialog(self.root, self.config)
        self.root.wait_window(dialog)
        if dialog.result is not None:
            self.config = dialog.result
            self.new_game()

    def draw(self):
        self.canvas.draw(self.board, self.hover_col, self.anim_piece)

    def refresh(self):
        if self.board.winner == 0:
            text = "Draw"
        elif self.board.winner is not None:
            text = f"{self.config.player_name(self.board.winner)} wins!"
        else:
            name = self.config.player_name(self.board.current_player)
            text = f"{name}'s turn"
        self.status.configure(text=text)
        self.draw()

    def hover(self, event):
        col = self.canvas.column_at(event.x)
        if not 0 <= event.y < self.canvas.winfo_height():
            col = None
        if col != self.hover_col:
            self.hover_col = col
            self.draw()

    def click(self, event):
        col = self.canvas.column_at(event.x)
        if col is not None and self.anim_piece is None:
            self.drop(col)

    def drop(self, col):
        target = self.board.get_next_open_row(col)
        if target is None:
            return
        player = self.board.current_player

        def step(row):
            if row >= target:
                self.anim_piece = None
                self.board.drop_piece(col)
                self.refresh()
            else:
                self.anim_piece = (col, row, player)
                self.draw()
                self.root.after(25, step, row + 0.5)

        step(-0.5)
