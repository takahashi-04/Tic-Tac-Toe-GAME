from ai import choose_action
from train import play_one_game

q_table = {}

for i in range(10000):
    play_one_game(q_table, 0.2, True)

def cpu_move():
    # ① AIが行動するマスを選ぶ
    action = choose_action(q_table, data, 0.0)

    # ② 選んだ座標を取得する
    r, c = action
    # ③ ボタンに×を表示する
    buttons[r][c].configure(text="×")
    # ④ dataを更新する
    data[r][c] = "×"
    # ⑤ 手番と勝敗を更新する
    next_turn()

import tkinter as tk
count = 0
game_over = False

root = tk.Tk()

def clicked(r, c):
    if game_over:
        return
    
    if count % 2 != 0:
        return

    mark = "○"
    
    if buttons[r][c]["text"] == " ":
        buttons[r][c].configure(text=mark)
        data[r][c] = mark
        next_turn()
        if not game_over:
            cpu_move()

def next_turn():
    global count
    count += 1
    if count % 2 == 0:
        mark = "○"
    else:
        mark = "×"

    turn_label.configure(text=f"{mark}の番です")
    check_winner()

def check_winner():
    global game_over
    winner = ""
    
    for i in range(3):
        if data[i][0] != "" and data[i][0] == data[i][1] and data[i][1] == data[i][2]:
            winner = data[i][0]
        elif data[0][i] != "" and data[0][i] == data[1][i] and data[1][i] == data[2][i]:
             winner = data[0][i]

    if data[1][1] != "" and data[0][0] == data[1][1] and data[1][1] == data[2][2]:
        winner = data[1][1]
    
    elif data[1][1] != "" and data[0][2] == data[1][1] and data[1][1] == data[2][0]:
        winner = data[1][1]
        
    if winner != "":
        turn_label.configure(text=f"{winner}の勝利")
        game_over = True
        return

    if count == 9:
        turn_label.configure(text="引き分け")
        game_over = True


def restart():
    global count, game_over

    count = 0
    game_over = False
    turn_label.configure(text="○の番です")
    for i in range(3):
        for j in range(3):
            buttons[i][j].configure(text=" ")
            data[i][j] = ""

root.title("○×ゲーム")
root.geometry("400x500")

title_label = tk.Label(root, text="○×ゲーム", font=("Arial", 24))
title_label.pack()
turn_label = tk.Label(root, text="○の番です", font=("Arial", 16))
turn_label.pack()

board_frame = tk.Frame(root)
board_frame.pack()

buttons = [
    [None, None, None],
    [None, None, None],
    [None, None, None]
]

data = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""]
]

for i in range(3):
    for j in range(3):
        board_button = tk.Button(board_frame, text=" ", width=6, height=3, font=("Arial", 20), command=lambda r=i, c=j: clicked(r, c))
        board_button.grid(row=i, column=j)
        buttons[i][j] = board_button


start_button = tk.Button(root, text="リスタート", command=restart)
start_button.pack()

root.mainloop()
