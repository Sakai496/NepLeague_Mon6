import docu.logic as logic
import time

FPS = 60
INTERVAL = 1.0 / FPS

# state = logic.nowState()  # 現在の状態を取得
state = logic.state  # 現在の状態を取得

def job(frame_count: int, state: str):
    # パターン1：状態（state）による分岐
    match state:
        case state if "1" <= state <= "5":
            idList = logic.make_idList()  # 問題のIDリストを取得
            quizList = logic.get_quiz_data(idList[int(state) - 1])  # クイズのデータを取得
            logic.show_question(quizList[0], state)  # 問題文を表示
            print("A:",quizList[1], "B:",quizList[2])     #選択肢の表示
            ans = bool(input("答えを入力（A/B）: ").strip().upper() == "A")  # ユーザーの回答を取得
            if ans:  # 正解かどうかを判定
                print("正解")
                state = str(int(state) + 1)  #次の問題に移行
                if state > "5":  # 5問目を超えた場合
                    state = "CLEAR"  # 状態を変更
            else:
                print("不正解")
                state = "FAILURE"  # 状態を変更
            print("解説:", quizList[3])  # 解説の表示
            print(state)
        case "CLEAR":
            print("全問正解")
            state = "TITLE"  # 状態を変更
        case "FAILURE":
            print("失敗")
            state = "TITLE"  # 状態を変更
        case "TITLE":
            if (input("タイトル画面 （Sキーで開始）: ").strip().upper() == "S"):
                state = "1"  # 状態を変更
        case "RUNNING":
            # パターン2：60回に1回（1秒ごと）など周期による分岐
            match frame_count % 60:
                case 0:
                    print("1秒経過（60フレーム目）")
                case _:
                    state = "STOP"  # 状態を変更
                    # pass  # 毎フレームの通常処理
        case "STOP":
            print("停止処理")
        case _:
            print("不明な状態")
    return state  # 状態を返す（必要に応じて）

next_time = time.perf_counter()
frame_count = 0
# current_state = state
# print(current_state)

try:
    while True:
        # job(frame_count, current_state)
        state = job(frame_count, state)
        # print("現在の状態:", state)
        frame_count += 1

        next_time += INTERVAL
        sleep_time = next_time - time.perf_counter()
        if sleep_time > 0:
            time.sleep(sleep_time)
        else:
            next_time = time.perf_counter()
except KeyboardInterrupt:
    pass


# quizQuestion, quizAnswer, quizExplanation = logic.get_quiz_data()
# print("問題:", quizQuestion)
# print("正解:", quizAnswer)
# print("解説:", quizExplanation)