print("実行されています！")

import time

preparation_s = time.perf_counter()

from openai import OpenAI
import sys
import json

api = OpenAI()

with open("test_002.json", "r", encoding="utf-8") as file:
    request_json_f = json.load(file)

with open("test_003.json", "r", encoding="utf-8") as file:
    data_json_f = json.load(file)

with open("test_004.json", "r", encoding="utf-8") as file:
    format_json_f = json.load(file)

in_json_f = str(str(request_json_f) + str(data_json_f))
preparation_e = time.perf_counter()

print(f"準備時間:{(preparation_e - preparation_s) * 1000}ms\n")

now_model = "gpt-6.1-terra"

it = 0
ot = 0
s_count = 0
dollar = 0
loop = True
while loop:
    # first
    f_s = time.perf_counter()

    f_answer = api.responses.create(
        model=now_model,
        input="まずは、検索の必要性を探ってください。" + in_json_f,
        text={
            "format": {
                "type": "json_schema",
                "name": "classification",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {"search": {"type": "boolean"}},
                    "required": ["search"],
                    "additionalProperties": False,
                },
            }
        },
    )

    f_it = f_answer.usage.input_tokens
    f_ot = f_answer.usage.output_tokens

    f_answer = json.loads(f_answer.output_text)

    f_e = time.perf_counter()
    print(f"検索の必要性:{f_answer['search']}\n判断時間:{(f_e - f_s) * 1000}ms\n")

    # second
    s_s = time.perf_counter()
    if f_answer["search"]:
        s_count += 1

        s_answer = api.responses.create(
            model=now_model,
            input="フォトコン、展覧会などを探してきてください。https://compe.japandesign.ne.jp/category/photo/などを参考にしても構いません。informationは上記に不足があったときにsufficientを付け、remarksは上記に不足があった場合や補足に使用し、personは応募できる名義について記し、web-siteはドメインレベルでなく、ある程度詳細にお願いします。。"
            + in_json_f,
            text=format_json_f,
            reasoning={"effort": "high"},
            max_output_tokens=7500,
        )

        s_it = s_answer.usage.input_tokens
        s_ot = s_answer.usage.output_tokens

        s_answer = json.loads(s_answer.output_text)

        with open("test_003.json", "w", encoding="utf-8") as file:
            json.dump(s_answer, file, ensure_ascii=False, indent=4)

        print("検索完了しました。")

    else:
        s_answer = api.responses.create(
            model=now_model, input=in_json_f, text=format_json_f
        )

        s_it = s_answer.usage.input_tokens
        s_ot = s_answer.usage.output_tokens

        s_answer = json.loads(s_answer.output_text)

        with open("test_003.json", "w", encoding="utf-8") as file:
            json.dump(s_answer, file, ensure_ascii=False, indent=4)
    s_e = time.perf_counter()

    it = f_it + s_it
    ot = f_ot + s_ot
    dollar = (
        it * (1 / 1000000) + ot * (5 / 1000000) + dollar + s_count * (10 / 1000)
    )  # 現在、6.1-terra用

    print(
        f"第二処理時間:{(s_e - s_s) * 1000}ms\n入力トークン:{it}\n出力トークン:{ot}\n使用モデル:{now_model}\n使用額:{dollar:.6f}USD\n出力先JSON:test_003.json\n正常終了。"
    )
    sys.exit()
