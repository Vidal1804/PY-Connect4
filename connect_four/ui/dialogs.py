import tkinter as tk
from tkinter import messagebox, ttk

from ..config import GameConfig


class ConfigDialog(tk.Toplevel):
    def __init__(self, parent, config):
        super().__init__(parent)
        self.title("Game settings")
        self.transient(parent)
        self.resizable(False, False)
        self.result = None
        self.fields = []
        form = ttk.Frame(self, padding=12)
        form.pack()
        for row, (label, value, low, high) in enumerate([
            ("Rows", config.rows, 4, 12),
            ("Columns", config.cols, 4, 14),
            ("Connect", config.connect_n, 3, 14),
        ]):
            ttk.Label(form, text=label).grid(row=row, column=0, sticky="w")
            var = tk.StringVar(value=value)
            self.fields.append(var)
            ttk.Spinbox(
                form, textvariable=var, from_=low, to=high, width=6
            ).grid(row=row, column=1, padx=8, pady=4)
        self.computer = tk.BooleanVar(value=config.mode == "PvAI")
        self.difficulty = tk.StringVar(value=config.ai_difficulty)
        ttk.Checkbutton(
            form, text="Play computer", variable=self.computer,
            command=self.update_level,
        ).grid(row=3, column=0, sticky="w")
        self.level = ttk.Combobox(
            form, values=("Easy", "Medium"), width=9,
            textvariable=self.difficulty,
        )
        self.level.grid(row=3, column=1, padx=8, pady=4)
        self.update_level()
        ttk.Button(form, text="Cancel", command=self.destroy).grid(
            row=4, column=0, pady=8
        )
        ttk.Button(form, text="Start game", command=self.submit).grid(
            row=4, column=1, pady=8
        )
        self.bind("<Escape>", lambda event: self.destroy())
        self.grab_set()

    def update_level(self):
        state = "readonly" if self.computer.get() else "disabled"
        self.level.configure(state=state)

    def submit(self):
        try:
            config = GameConfig(*(int(var.get()) for var in self.fields))
            config.validate()
        except ValueError as error:
            messagebox.showwarning("Board settings", str(error), parent=self)
            return
        config.mode = "PvAI" if self.computer.get() else "PvP"
        config.ai_difficulty = self.difficulty.get()
        self.result = config
        self.destroy()
