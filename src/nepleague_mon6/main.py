import time

import logic

FPS = 60
INTERVAL = 1.0 / FPS

num_questions = 5  # クイズの問題数

state = logic.state  # 現在の状態を取得
idList = None  # 問題のIDリストを初期化

def job(frame_count: int, state: str, idList: list[str]):
    # パターン1：状態（state）による分岐
    match state:
        case state if "1" <= state <= str(num_questions):  # 1～5問目の範囲で処理
            if(state == "1"):
                idList = logic.make_idList(num_questions)  # 問題のIDリストを取得
            quizList = logic.get_quiz_data(idList[int(state) - 1])  # クイズのデータを取得
            print(f"{state}問目")
            print("問題:", quizList[0])         #問題文の表示
            print("A:",quizList[1], "B:",quizList[2])     #選択肢の表示
            print("答えを入力（A/B）: " ) 
            ans = str(input().strip().upper())  # ユーザーの回答を取得
            if ans == "A":  # 正解かどうかを判定
                print("正解")
                state = str(int(state) + 1)  #次の問題に移行
                if state > str(num_questions):  # 問題数の上限を超えた場合
                    state = "CLEAR"  # 状態を変更
            else:
                print("不正解")
                state = "FAILURE"  # 状態を変更
            print("解説:", quizList[3])  # 解説の表示
        case "CLEAR":
            print("全問正解")
            state = logic.clear()  # 状態を変更
        case "FAILURE":
            print("失敗")
            state = logic.failure()  # 状態を変更
        case "TITLE":
            print("タイトル画面 （Sキーで開始）: ")
            state = logic.title()  # 状態を変更
        # case "RUNNING":
        #     # パターン2：60回に1回（1秒ごと）など周期による分岐
        #     match frame_count % 60:
        #         case 0:
        #             print("1秒経過（60フレーム目）")
        #         case _:
        #             state = "STOP"  # 状態を変更
        #             # pass  # 毎フレームの通常処理
        # case "STOP":
        #     print("停止処理")
        # case _:
        #     print("不明な状態")
    return state, idList  # 状態を返す（必要に応じて）

next_time = time.perf_counter()
frame_count = 0
# current_state = state
# print(current_state)

try:
    while True:
        # job(frame_count, current_state)
        state, idList = job(frame_count, state, idList)  
        frame_count += 1

        next_time += INTERVAL
        sleep_time = next_time - time.perf_counter()    #1/60秒(1F)までの時間を計算
        if sleep_time > 0:                              #まだ猶予があれば
            time.sleep(sleep_time)                      #1Fまで待機
        else:                                           #1Fたてば
            next_time = time.perf_counter()             #次のフレームに更新(差をリセット)
except KeyboardInterrupt:
    pass

