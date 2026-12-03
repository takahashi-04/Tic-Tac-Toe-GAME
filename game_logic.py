import random

def random_move(board):
    empty_cells = []

    # 空いているマスを調べる
    for i in range(3):
        for j in range(3):
            if board[i][j] == "":
                empty_cells.append((i, j))

    if not empty_cells:
        return None

    # ランダムに1マス選ぶ
    selected = random.choice(empty_cells)
    return selected

def find_winner(board):
    for i in range(3):
        # 横方向の勝敗判定
        if board[i][0] != "" and board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]

        # ここに縦方向の判定を追加する
        elif board[0][i] != "" and board[0][i] == board[1][i] == board[2][i]:
            return board[0][i]
        
    # ここに斜め方向の判定を追加する
    if board[1][1] != "" and board[0][0] == board[1][1] and board[1][1] == board[2][2]:
        return board[1][1]
        
    elif board[1][1] != "" and board[0][2] == board[1][1] and board[1][1] == board[2][0]:
        return board[1][1]

    return None

def check_result(board):
    winner = find_winner(board)
    if winner is not None:
        return winner

    if all(cell != "" for row in board for cell in row):
        return "引き分け"

    return None

if __name__ == "__main__":
    board = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""]
    ]

    state = tuple(tuple(row) for row in board)

    print(random_move(board))
