import random

def board_to_state(board):
    # boardをタプルのタプルに変換して返す
    return tuple(tuple(row) for row in board)


def get_q_value(q_table, board, action):
    # board_to_state()で盤面を変換
    state = board_to_state(board)

    # q_tableからQ値を取得する
    return q_table.get((state, action), 0.0)

def choose_action(q_table, board, epsilon):
    # ① 空いているマスを調べる
    empty_cells = []

    for i in range(3):
        for j in range(3):
            if board[i][j] == "":
                empty_cells.append((i, j))

    if not empty_cells:
        return None
    
    # ② ランダムに探索するか判断する
    if random.random() < epsilon:
        # ランダムに選択する
        selected = random.choice(empty_cells)
        return selected
    else:
        # Q値の高い行動を選択する
        # ③ 探索しない場合はQ値が最大のマスを選ぶ
        best_value = float("-inf")
        best_actions = []

        for action in empty_cells:
            value = get_q_value(q_table, board, action)
        
            if value > best_value:
                best_value = value
                best_actions = [action]

            elif value == best_value:
                best_actions.append(action)
        
        # ④ 選んだ座標を返す
        selected = random.choice(best_actions)
        return selected

def update_q_terminal(q_table, board, action, reward, alpha):
    # ① 盤面をタプルに変換する
    state = board_to_state(board)
    # ② 現在のQ値を取得する
    old_q = get_q_value(q_table, board, action)
    # ③ 学習率と報酬から新しいQ値を計算する
    new_q = old_q + alpha * (reward - old_q)
    # ④ Qテーブルの値を更新する
    q_table[(state, action)] = new_q
    return q_table[(state, action)]

def update_q_nonterminal(
    q_table, board, action, next_board, alpha, gamma
):
    state = board_to_state(board)
    # ① 現在のQ値を取得する
    old_q = get_q_value(q_table, board, action)
    # ② 次の盤面で選べる空きマスを調べる
    next_values = []
    
    for i in range(3):
        for j in range(3):
            if next_board[i][j] == "":
                value = get_q_value(q_table, next_board, (i, j))
                next_values.append(value)

    # ③ 次の盤面の最大Q値を取得する
    if next_values:
        max_q = max(next_values)
    else:
        max_q = 0.0

    # ④ Q学習の計算式で新しいQ値を求める
    new_q = old_q + alpha * (gamma * max_q - old_q)

    # ⑤ Qテーブルに保存する
    q_table[(state, action)] = new_q
    return q_table[(state, action)]

if __name__ == "__main__":
    # 未登録の盤面でのテスト
    board2 = [
        ["", "", ""],
        ["", "○", ""],
        ["", "", ""]
    ]

    next_board2 = [
        ["×", "", ""],
        ["", "○", ""],
        ["", "", "○"]
    ]

    q_table2 = {}

    update_q_nonterminal(
        q_table2, board2, (0, 0),
        next_board2, 0.1, 0.9
    )

    print(get_q_value(q_table2, board2, (0, 0)))