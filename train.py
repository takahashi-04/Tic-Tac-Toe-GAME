from game_logic import check_result, random_move
from ai import (
    choose_action,
    update_q_terminal,
    update_q_nonterminal
)

def play_one_game(q_table, epsilon, learn):
    board = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""]
    ]

    previous_board = None
    previous_action = None
    # ここに対戦処理を実装する
    while True:
        # RamdomCPU
        action = random_move(board)
        r, c = action
        board[r][c] = "○"

        result = check_result(board)

        if result is not None:
            if previous_board is not None:
                if result == "○":
                    reward = -1
                else:
                    reward = 0
                
                if learn:
                    update_q_terminal(q_table, previous_board, previous_action, reward, 0.1)

            return result
        
        next_board = board
        if previous_board is not None:
            if learn:
                update_q_nonterminal(q_table, previous_board, previous_action, next_board, 0.1, 0.9)
        
        # learn_AI
        before_board = [row.copy() for row in board]
        action = choose_action(q_table, before_board, epsilon)
        r, c = action
        board[r][c] = "×"
        previous_board = before_board
        previous_action = action

        result = check_result(board)
        if result is not None:
            if previous_board is not None:
                if result == "×":
                    reward = 1
                else:
                    reward = 0
                
                if learn:
                    update_q_terminal(q_table, previous_board, previous_action, reward, 0.1)

            return result
        
if __name__ == "__main__":
    win_count = 0
    lose_count = 0
    draw_count = 0
    q_table = {}

    # 学習前のAI
    before_q_table = q_table.copy()

    for i in range(1000):
        match_result = play_one_game(before_q_table, 0.0, False)
        if match_result == "○":
            lose_count += 1
        elif match_result == "×":
            win_count += 1
        else:
            draw_count += 1

    before_lose = lose_count
    before_win = win_count
    before_draw = draw_count
    win_count = 0
    lose_count = 0
    draw_count = 0

    for i in range(10000):
        match_result = play_one_game(q_table, 0.2, True)
        if match_result == "○":
            lose_count += 1
        elif match_result == "×":
            win_count += 1
        else:
            draw_count += 1

    win_count = 0
    lose_count = 0
    draw_count = 0

    # 学習後のAI
    after_q_table = q_table.copy()

    for i in range(1000):
        match_result = play_one_game(after_q_table, 0.0, False)
        if match_result == "○":
            lose_count += 1
        elif match_result == "×":
            win_count += 1
        else:
            draw_count += 1

    after_lose = lose_count
    after_win = win_count
    after_draw = draw_count

    print(f"学習前\n 勝利: {before_win}\n 敗北: {before_lose}\n 引き分け: {before_draw}\n 勝率: {before_win * 100 / (before_win + before_lose + before_draw)}%\n")
    print(f"学習後\n 勝利: {after_win}\n 敗北: {after_lose}\n 引き分け: {after_draw}\n 勝率: {after_win * 100 / (after_win + after_lose + after_draw)}%\n")
    print(f"学習前Qテーブル: {len(before_q_table)}\n学習後Qテーブル: {len(after_q_table)}")
