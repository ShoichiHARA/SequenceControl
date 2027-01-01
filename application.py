import tkinter as tk
from tkinter import colorchooser as cc
from tkinter import filedialog as fd


# メインウインドウ
class MainWin(tk.Frame):
    def __init__(self: tk.Tk, master):
        super().__init__(master)  # 親クラス継承
        self.pack()

        # ウインドウの定義
        self.master.title()
