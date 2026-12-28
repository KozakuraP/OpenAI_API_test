from openai import OpenAI

client = OpenAI()  # APIの云々を作成。APIキーをいい感じに取得したり、サバとの初期設定をやったりする。変数名は何でもよい。

print("実行されてます！")

loop = 0
while loop == 0:
    ip = input("User:")
    if ip == "exit":
        loop = 1
    else:
        answer = client.responses.create(  # レスポンスAPI。つまり、返答を作成する。imagesとかに変えると画像とかになる。  # 新しくもの(一個上のやつ、今回はレスポンス)を作る
            model="gpt-6-luna",  # モデルを選択。ここミスると高いやつ選んでバカみたいな請求が来る
            input=ip,  # 送るテキスト。今回は事前に用意していたipという変数
        )  # これによって色んな情報が得られる。
        # A=という代入の場合、次の.以降のもの(応答したID、トークンの使用量等)が様々入っている。このままprintすると、なにが出るかわかったもんじゃない。

        answer_text = answer.output_text
        answer_i_token = answer.usage.input_tokens
        answer_o_token = answer.usage.output_tokens

        print(
            "AI:"  # 実行時の見栄えをいい感じにする。以降のstrをくっつける
            + answer_text,
            "\n",
            "it:" + str(answer_i_token),
            "\n",
            "ot:" + str(answer_o_token),
        )

print("終了します！")
