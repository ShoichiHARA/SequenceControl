import tkinter as tk
from tkinter import colorchooser as cc
from tkinter import filedialog as fd
import language


# メインウインドウ
class MainWin(tk.Frame):
    def __init__(self: tk.Tk, master):
        super().__init__(master)  # 親クラス継承
        self.pack()

        # 定義
        self.lag = language.Language("JPN")    # 言語

        self.fil = None                        # ファイルタブ

        # ウインドウの定義
        self.master.title(self.lag.ttl)        # ウインドウタイトル
        self.master.geometry("400x300")        # ウインドウサイズ
        self.master.state("zoomed")            # ウインドウ最大化
        self.master.resizable(False, False)    # サイズ変更禁止


# アプリケーション
def application():
    root = tk.Tk()              # Tkinterインスタンス生成
    app = MainWin(master=root)  # アプリケーション実行
    app.mainloop()              # ウインドウの描画
