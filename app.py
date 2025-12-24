from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# 入力履歴を保存するリスト
name_history = []

@app.route("/", methods=["GET", "POST"])
def index():
    name = None
    greeting = None

    if request.method == "POST":
        action = request.form.get("action")

        # 履歴削除ボタンが押された場合
        if action == "clear":
            name_history.clear()
            return render_template(
                "index.html",
                name=None,
                greeting=None,
                history=[]
            )

        # 名前送信の場合
        if action == "send":
            name = request.form.get("name")

            if name and name not in name_history:
                name_history.append(name)

            hour = datetime.now().hour

            if 5 <= hour <= 10:
                greeting = "おはようございます"
            elif 11 <= hour <= 17:
                greeting = "こんにちは"
            else:
                greeting = "こんばんは"

    return render_template(
        "index.html",
        name=name,
        greeting=greeting,
        history=name_history[-5:]
    )

if __name__ == "__main__":
    app.run(debug=True)
