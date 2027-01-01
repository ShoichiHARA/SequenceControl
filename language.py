class Language:
    lg_list = ["ENG", "JPN"]

    def __init__(self, lg="JPN"):
        self.lg = lg
        i = self.lg_list.index(self.lg)
        self.ttl = output(i, ["Sequence Control", "シーケンス制御"])
        self.fil = output(i, ["File", "ファイル"])
        self.new = output(i, ["New", "新規作成"])
        self.sim = output(i, ["Simulation", "シミュレーション"])
        self.stt = output(i, ["Start", "開始"])
        self.stp = output(i, ["Stop", "停止"])
        self.rst = output(i, ["Reset", "初期化"])


# 配列から1つ出力
def output(a, lst):
    return lst[a]
