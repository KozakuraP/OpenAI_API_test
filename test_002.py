from openai import OpenAI
import json

set = OpenAI()

print("実行されてます！")  # 実行確認

ip = "JSON形式で以降の文を分類してください。「"
ip += input("何について聞きたいですか？")
ip += "」"

print(ip)

answer = set.responses.create(
    model="gpt-6-luna",
    input=ip,
    text={
        "format": {  # フォーマットを指定
            "type": "json_schema",  # json_schema,jsonスキーマという形式に指定。いったんおまじない
            "name": "classification",  # 出力形式の名前。おまじない
            "strict": True,  # 以降のスキーマの厳密性(指定したフォーマットをきちんと守る)を確保するかどうか。trueで確保。
            "schema": {
                "type": "object",  # jsonの最上位がオブジェクトであることを示す。jsonの理解が甘くなにを行っているかわからない
                "properties": {
                    "category": {  # categoryというキーを作成
                        "type": "string",  # そいつの値はstring、つまり文字列型である
                        "enum": [
                            "food",
                            "question",
                            "chat",
                            "other",
                        ],  # 中身はこのlistの中身から選ぶ
                    },
                    "need_action": {
                        "type": "boolean"
                    },  # need_actiontというキーは真理値で選ぶ事を指定
                    "reason": {"type": "string"},  # 自由に文字列型を作成
                },
                "required": [
                    "category",
                    "need_action",
                    "reason",
                ],  # このlistの中に入ってるキーは絶対に作成しろ、という命令
                "additionalProperties": False,  # 勝手にキーを追加するな、という命令
            },
        }
    },
)
deta = json.loads(answer.output_text)  # strをjsonの型(dict)に

answer_text = str(
    deta["category"]
    + "\n"
    + str(deta["need_action"])  # 真理値なため
    + "\n"
    + deta["reason"]
)
answer_i_token = answer.usage.input_tokens
answer_o_token = answer.usage.output_tokens

print(answer_text + "\n" + str(answer_i_token) + "\n" + str(answer_o_token))

# json書き込み
with open(  # jsonを開く
    "test_001.json",  # ファイルを指定
    "w",  # 書き込む動作をすると宣言
    encoding="utf-8",  # utf-8で読み書きをする
) as f:  # unknown、おまじない
    f.write(answer.output_text)  # このように書き込む

print("終了します")
