import json
import random

state = "TITLE"  # 状態の初期化

with open("quiz.json", "r", encoding="utf-8") as file:
  quizData = json.load(file)  # 辞書型として読み込まれる

def make_idList():
    idList = [item["id"] for item in quizData]  #id全体が含まれるリストを作成
    random.shuffle(idList)  # リストをシャッフルしてランダムな順序にする
    return idList

def get_quiz_data(id):
    nowQuiz = next((item for item in quizData if item.get('id') == id), None)
    if nowQuiz:
        return nowQuiz["question"], nowQuiz["correct"], nowQuiz["wrong"], nowQuiz["explanation"], nowQuiz["time"]


def show_question(question, state):
    print(f"{state}問目")
    print("問題:", question)         #問題文の表示


def clear():
    print("全問正解")
    global state
    state = "TITLE"  # 状態を変更

# def nowState():
#     return state  # 現在の状態を返す（例として固定値を返す）
