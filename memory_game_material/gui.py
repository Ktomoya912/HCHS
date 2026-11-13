"""完成済みの表示・入力・タイマー。学習者は編集不要。"""
import tkinter as tk
import traceback
import logic


class MemoryGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("神経衰弱 | HCHS Python教材")
        self.root.geometry("640x690")
        self.root.minsize(540, 620)
        self.root.configure(bg="#f3f5f8")
        self.game = None
        self.pending = None
        self.locked = False
        self.status = tk.StringVar(value="「はじめから」を押してください。")
        self.counter = tk.StringVar(value="めくった回数：—")
        tk.Label(root, text="神経衰弱", font=("", 26, "bold"), bg="#f3f5f8").pack(pady=(20, 3))
        tk.Label(root, text="同じ数字のペアを8組見つけよう", bg="#f3f5f8").pack()
        tk.Label(root, textvariable=self.counter, bg="#f3f5f8", font=("", 13)).pack(pady=12)
        board = tk.Frame(root, bg="#f3f5f8")
        board.pack(fill="both", expand=True, padx=24)
        self.buttons = []
        for index in range(16):
            button = tk.Button(board, text="?", font=("", 24, "bold"),
                               command=lambda i=index: self.choose(i))
            button.grid(row=index // 4, column=index % 4, sticky="nsew", padx=5, pady=5)
            self.buttons.append(button)
        for index in range(4):
            board.rowconfigure(index, weight=1)
            board.columnconfigure(index, weight=1)
        tk.Label(root, textvariable=self.status, wraplength=540, justify="left",
                 bg="#f3f5f8", height=4).pack(fill="x", padx=24, pady=6)
        tk.Button(root, text="はじめから", command=self.restart, font=("", 12)).pack(pady=(0, 16))
        self.draw()

    def fail(self, message):
        self.locked = True
        self.status.set(message + "\nlogic.pyを修正して、ウィンドウを閉じて再起動してください。")
        for button in self.buttons:
            button.configure(state="disabled")

    def restart(self):
        if self.pending is not None:
            self.root.after_cancel(self.pending)
            self.pending = None
        self.locked = False
        self.game = None
        try:
            candidate = logic.create_game(8)
            if candidate is None:
                self.draw()
                self.status.set("課題1・2を実装すると、ゲームを開始できます。")
                return
            keys = {"cards", "face_up", "matched", "selected", "attempts"}
            if not isinstance(candidate, dict) or not keys <= candidate.keys():
                raise ValueError("create_gameの戻り値のキーを確認してください。")
            if any(len(candidate[key]) != 16 for key in ("cards", "face_up", "matched")):
                raise ValueError("cards・face_up・matchedは16要素のリストにしてください。")
            self.game = candidate
            self.status.set("カードを2枚選んでください。")
            self.draw()
        except Exception as error:
            traceback.print_exc()
            self.fail(f"開始処理：{type(error).__name__}: {error}")

    def choose(self, index):
        if self.game is None or self.locked:
            return
        try:
            result = logic.flip_card(self.game, index)
            if result is None:
                self.fail("flip_cardの戻り値がありません。課題3・4を確認してください。")
                return
            if result is False:
                return
            if result is not True:
                raise ValueError("flip_cardはTrueかFalseを返してください。")
            self.draw()
            result = logic.resolve_turn(self.game)
            if result == "waiting":
                self.status.set("もう1枚選んでください。")
            elif result == "match":
                cleared = logic.is_cleared(self.game)
                if cleared is True:
                    self.status.set(f"クリア！ {self.game['attempts']}回で全ペアを発見しました。")
                elif cleared is False:
                    self.status.set("ペア成立！ 次の2枚を選んでください。")
                else:
                    self.status.set("ペア成立！ クリア表示は課題8を実装すると使えます。")
                self.draw()
            elif result == "mismatch":
                # 待ち時間だけを担当する。裏返す対象や可否の判定はlogic.pyが担当。
                self.locked = True
                self.status.set("違う数字でした。少し待つと裏に戻ります。")
                self.pending = self.root.after(900, self.finish_delay)
            elif result is None:
                self.status.set("めくる処理を確認できました。次は課題5・6を実装してください。")
            else:
                raise ValueError("resolve_turnの戻り値を確認してください。")
        except Exception as error:
            traceback.print_exc()
            self.fail(f"カード操作：{type(error).__name__}: {error}")

    def finish_delay(self):
        self.pending = None
        try:
            logic.hide_unmatched(self.game)
            self.locked = False
            self.draw()
            if self.game["selected"]:
                self.fail("裏返す処理が未完成です。課題7を確認してください。")
            else:
                self.status.set("カードを2枚選んでください。")
        except Exception as error:
            traceback.print_exc()
            self.fail(f"裏返す処理：{type(error).__name__}: {error}")

    def draw(self):
        if self.game is None:
            self.counter.set("めくった回数：—")
            for button in self.buttons:
                button.configure(text="?", state="disabled", bg="#dfe5ef")
            return
        self.counter.set(f"めくった回数：{self.game['attempts']}")
        for index, button in enumerate(self.buttons):
            face_up = self.game["face_up"][index]
            matched = self.game["matched"][index]
            button.configure(text=str(self.game["cards"][index]) if face_up else "?",
                             bg="#bce5ce" if matched else "#ffffff" if face_up else "#dfe5ef",
                             state="normal")


if __name__ == "__main__":
    root = tk.Tk()
    MemoryGameApp(root)
    root.mainloop()
