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
        self.bar = tk.Menu(self.master)        # メニューバー実体

        self.fil = File(self)                  # ファイルタブ
        self.edi = Edit(self)                  # 編集タブ
        self.sim = Simulation(self)            # シミュレーションタブ
        self.set = Setting(self)               # 設定タブ
        self.viw = View(self)                  # 表示タブ
        self.hlp = None                        # ヘルプタブ
        self.men = Menu(self)                  # メニューバー

        # ウインドウの定義
        self.master.title(self.lag.ttl)        # ウインドウタイトル
        # self.master.geometry("400x300")        # ウインドウサイズ
        self.master.state("zoomed")            # ウインドウ最大化
        self.master.resizable(False, False)    # サイズ変更禁止


# メニューバークラス
class Menu:
    lst = ["FIL", "EDI", "SIM", "SET", "VIW", "HLP"]

    def __init__(self, mw: MainWin):
        # 定義
        self.mw = mw

        # 設定
        self.mw.master.configure(menu=self.mw.bar)  # メニューバー追加
        self.mw.bar.add_cascade(label=self.mw.lag.fil, menu=self.mw.fil.men)  # ファイルメニュー追加
        self.mw.fil.menu()                                                    # ファイルメニュー中身
        self.mw.bar.add_cascade(label=self.mw.lag.edi, menu=self.mw.edi.men)  # 編集メニュー追加
        self.mw.bar.add_cascade(label=self.mw.lag.sim, menu=self.mw.sim.men)  # シミュレーションメニュー追加
        self.mw.sim.menu()                                                    # シミュレーションメニュー中身
        self.mw.bar.add_cascade(label=self.mw.lag.set, menu=self.mw.set.men)  # 設定メニュー追加
        self.mw.bar.add_cascade(label=self.mw.lag.viw, menu=self.mw.viw.men)  # 表示メニュー追加
        self.mw.viw.menu()                                                    # 表示メニュー中身


# 編集タブクラス
class Edit:
    def __init__(self, mw: MainWin):
        # 定義
        self.mw = mw                         # メインウインドウ
        self.frm = tk.Frame(self.mw.master)  # フレーム
        self.men = tk.Menu(self.mw.bar, tearoff=0)  # 編集メニュー

        # 設定

    # ウィジェット
    def widgets(self):
        pass

    # メニュー追加
    def menu(self):
        pass


# シミュレーションタブ
class Simulation:
    def __init__(self, mw: MainWin):
        # 定義
        self.mw = mw                                # メインウインドウ
        self.frm = tk.Frame(self.mw.master)         # フレーム
        self.men = tk.Menu(self.mw.bar, tearoff=0)  # シミュレーションメニュー

        # 設定

    # ウィジェット
    def widgets(self):
        pass

    # メニュー追加
    def menu(self):
        self.men.add_command(label=self.mw.lag.stt)
        self.men.add_command(label=self.mw.lag.stp)


# 設定タブ
class Setting:
    def __init__(self, mw: MainWin):
        # 定義
        self.mw = mw                                # メインウィンドウ
        self.frm = tk.Frame(self.mw.master)         # フレーム
        self.men = tk.Menu(self.mw.bar, tearoff=0)  # 設定メニュー

        # 設定

    # ウィジェット
    def widgets(self):
        pass

    # メニュー追加
    def menu(self):
        pass


# 表示タブ
class View:
    def __init__(self, mw: MainWin):
        # 定義
        self.mw = mw                                # メインウインドウ
        self.frm = tk.Frame(self.mw.master)         # フレーム
        self.men = tk.Menu(self.mw.bar, tearoff=0)  # 表示メニュー

    # ウィジェット
    def widgets(self):
        pass

    # メニュー追加
    def menu(self):
        self.men.add_command(label=self.mw.lag.lad, command=None)  # ラダー図
        self.men.add_command(label=self.mw.lag.dvc, command=None)  # デバイスコメント
        self.men.add_command(label=self.mw.lag.ioa, command=None)  # 割付表
        self.men.add_command(label=self.mw.lag.dev, command=None)  # デバイス


# ファイルタブ
class File:
    def __init__(self, mw: MainWin):
        # 定義
        self.mw = mw                         # メインウインドウ
        self.frm = tk.Frame(self.mw.master)  # フレーム
        self.men = tk.Menu(self.mw.bar, tearoff=0)  # ファイルメニュー

        # 設定

    # ウィジェット
    def widgets(self):
        pass

    # メニュー追加
    def menu(self):
        self.men.add_command(label=self.mw.lag.new, command=None)  # 新規作成
        self.men.add_command(label=self.mw.lag.opn, command=None)  # 開く
        self.men.add_command(label=self.mw.lag.sav, command=None)  # 上書き保存
        self.men.add_command(label=self.mw.lag.sva, command=None)  # 名前を付けて保存
        self.men.add_separator()                                   # セパレータ
        self.men.add_command(label=self.mw.lag.imp, command=None)  # インポート
        self.men.add_command(label=self.mw.lag.exp, command=None)  # エクスポート


# アプリケーション
def application():
    root = tk.Tk()              # Tkinterインスタンス生成
    app = MainWin(master=root)  # アプリケーション実行
    app.mainloop()              # ウインドウの描画
