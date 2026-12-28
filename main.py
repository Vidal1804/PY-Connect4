import tkinter as tk

if __package__:
    from .connect_four.ui.app import ConnectFourGUI
else:
    from connect_four.ui.app import ConnectFourGUI


def main() -> None:
    root = tk.Tk()
    ConnectFourGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
