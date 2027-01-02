class Language:
    lg_list = ["ENG", "JPN"]

    def __init__(self, lg="JPN"):
        self.lg = lg
        i = self.lg_list.index(self.lg)
        self.ttl = output(i, ["Sequence Control", "シーケンス制御"])
        self.fil = output(i, ["File", "ファイル"])
        self.new = output(i, ["New", "新規作成"])
        self.opn = output(i, ["Open", "開く"])
        self.sav = output(i, ["Save", "上書き保存"])
        self.sva = output(i, ["Save as", "名前を付けて保存"])
        self.imp = output(i, ["Import", "インポート"])
        self.exp = output(i, ["Export", "エクスポート"])
        self.edi = output(i, ["Edit", "編集"])
        self.sim = output(i, ["Simulation", "シミュレーション"])
        self.stt = output(i, ["Start", "開始"])
        self.stp = output(i, ["Stop", "停止"])
        self.rst = output(i, ["Reset", "初期化"])
        self.set = output(i, ["Setting", "設定"])
        self.viw = output(i, ["View", "表示"])
        self.lad = output(i, ["Ladder Diagram", "ラダー図"])
        self.dvc = output(i, ["Device Comment", "デバイスコメント"])
        self.ioa = output(i, ["I/O Assignment", "I/O割付表"])
        self.dev = output(i, ["Device", "デバイス"])
        self.hlp = output(i, ["Help", "ヘルプ"])


# 配列から1つ出力
def output(a, lst):
    return lst[a]
