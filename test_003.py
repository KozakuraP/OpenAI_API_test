from openai import OpenAI  # OpenAIapi
import time  # 動作時間計測用
import sys  # 強制終了用
import json  # json形式にフォーマットする用。今回は保存しない

s_s = time.perf_counter()

api = OpenAI()

print("実行されてます！")

s_e = time.perf_counter()

loop = True
it = 0
dollar = 0
s_count = 0

while loop:
    search_ip_zero = input("質問したいことなどを入力してください:")
    search_ip = f"以降について、検索すべきか判断してください。また、text_ipには、検索すべき内容を書いてください。:{search_ip_zero}"

    f_s = time.perf_counter()

    if search_ip_zero == "exit":
        print("終了します")
        sys.exit()

    search_ans = api.responses.create(
        model="gpt-6.1-terra",
        input=search_ip,
        text={
            "format": {
                "type": "json_schema",
                "name": "classification",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "search": {"type": "boolean"},
                        "text_ip": {"type": "string"},
                    },
                    "required": ["search", "text_ip"],
                    "additionalProperties": False,
                },
            }
        },
    )

    search_ans_d = json.loads(search_ans.output_text)
    print(f"検索:{str(search_ans_d['search'])}\n 内容:{search_ans_d['text_ip']}")

    f_e = time.perf_counter()
    se_s = time.perf_counter()

    if search_ans_d["search"]:
        text_ans = api.responses.create(
            model="gpt-6.1-terra",
            tools=[{"type": "web_search"}],
            input=search_ans_d["text_ip"],
        )

        s_a_it = search_ans.usage.input_tokens
        s_a_ot = search_ans.usage.output_tokens
        t_a_it = text_ans.usage.input_tokens
        t_a_ot = text_ans.usage.output_tokens
        print(f"s_it:{s_a_it}\n s_ot:{s_a_ot}\n t_it:{t_a_it}\n t_ot:{t_a_ot}")

        print(f"結果:{text_ans.output_text}")

        it = s_a_it + t_a_it
        ot = s_a_ot + t_a_ot

        s_count += 1

    else:
        mono_ans = api.responses.create(model="gpt-6.1-terra", input=search_ip_zero)

        s_a_it = search_ans.usage.input_tokens
        s_a_ot = search_ans.usage.output_tokens
        m_a_it = mono_ans.usage.input_tokens
        m_a_ot = mono_ans.usage.output_tokens

        print(f"s_it:{s_a_it}\n s_ot:{s_a_ot}\n m_it:{m_a_it}\n m_ot:{m_a_ot}")

        print(f"結果:{mono_ans.output_text}")

        it = s_a_it + m_a_it
        ot = s_a_ot + m_a_ot

    se_e = time.perf_counter()

    dollar = it * (1 / 1000000) + ot * (5 / 1000000) + dollar + s_count * (10 / 1000)

    print(f"現在、{dollar}ドル")

    print(f"実行時間\n初期:{s_e - s_s}\必要性判断:{f_e - f_s}\n出力:{se_e - se_s}")

    if dollar >= 0.1:
        print("0.1ドルを超過！終了します！")
        sys.exit()
