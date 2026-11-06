
"""学習者は編集しなくてよい共通GUI。標準ライブラリ tkinter のみ使用。"""
import tkinter as tk

BG = "#bbada0"
COLORS = {0:"#cdc1b4",2:"#eee4da",4:"#ede0c8",8:"#f2b179",16:"#f59563",32:"#f67c5f",64:"#f65e3b",128:"#edcf72",256:"#edcc61",512:"#edc850",1024:"#edc53f",2048:"#edc22e"}

def launch(logic, step):
    root = tk.Tk()
    root.title(f"2048 学習 STEP {step:02d}")
    root.configure(bg="#faf8ef")
    board = logic.empty_board()
    score = 0
    count = 0
    labels = []
    score_var = tk.StringVar(value="スコア: 0")
    message_var = tk.StringVar(value="例題盤面で動作確認してみよう")
    tk.Label(root,text=f"2048 / STEP {step:02d}",font=("Arial",21,"bold"),bg="#faf8ef").pack(pady=(10,2))
    tk.Label(root,textvariable=score_var,font=("Arial",13),bg="#faf8ef").pack()
    field = tk.Frame(root,bg=BG,padx=7,pady=7)
    field.pack(padx=12,pady=10)
    for r in range(4):
        line = []
        for c in range(4):
            cell = tk.Label(field, width=5,height=2,font=("Arial",20,"bold"),bg=COLORS[0])
            cell.grid(row=r,column=c,padx=3,pady=3)
            line.append(cell)
        labels.append(line)
    def draw():
        score_var.set(f"スコア: {score}")
        for r in range(4):
            for c in range(4):
                value = board[r][c]
                labels[r][c].configure(text=str(value) if value else "",bg=COLORS.get(value,"#3c3a32"),fg="#776e65" if value <= 4 else "#ffffff")
    def restart():
        nonlocal board,score,count
        board = logic.empty_board()
        score = 0
        count = 0
        if step >= 6:
            logic.add_random_tile(board)
            logic.add_random_tile(board)
        message_var.set("新しいゲーム")
        draw()
    def example():
        nonlocal board,score,count
        score = 0
        if step == 7:
            board = [row[:] for row in (logic.WIN_EXAMPLE if count % 2 == 0 else logic.LOSE_EXAMPLE)]
            count += 1
        else:
            board = logic.load_example()
        message_var.set("例題盤面")
        draw()
    def add_tile():
        if step < 2:
            return
        if not logic.add_random_tile(board):
            message_var.set("空きマスがありません")
        draw()
    def move(direction):
        nonlocal board,score
        if step < 3:
            return
        if step == 3:
            if direction != "left":
                return
            board = [logic.compress_left(row) for row in board]
        elif step == 4:
            if direction != "left":
                return
            next_board = []
            for row in board:
                row, points = logic.merge_left(row)
                next_board.append(row)
                score += points
            board = next_board
        elif step == 5:
            board, points = logic.move_board(board,direction)
            score += points
        else:
            board, points, changed = logic.apply_move(board,direction)
            score += points
        if step == 7:
            if logic.is_won(board):
                message_var.set("2048達成！")
            elif logic.is_game_over(board):
                message_var.set("ゲームオーバー")
            else:
                message_var.set("矢印キーで移動")
        draw()
    buttons = tk.Frame(root,bg="#faf8ef")
    buttons.pack()
    tk.Button(buttons,text="新しいゲーム",command=restart).pack(side="left",padx=3)
    tk.Button(buttons,text="例題盤面",command=example).pack(side="left",padx=3)
    if step in (2,3,4,5):
        tk.Button(buttons,text="タイルを追加",command=add_tile).pack(side="left",padx=3)
    tk.Label(root,textvariable=message_var,bg="#faf8ef").pack(pady=8)
    directions={"Left":"left","Right":"right","Up":"up","Down":"down","a":"left","d":"right","w":"up","s":"down"}
    for key,direction in directions.items():
        root.bind("<"+key+">",lambda e,d=direction: move(d))
    root.bind("<Escape>",lambda e:root.destroy())
    restart()
    root.mainloop()
