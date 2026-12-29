import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from sandbox import run_python
from trace import save_trace

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("找不到 GEMINI_API_KEY，请检查 .env 文件！")

client = OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

tools = [
    {
        "type": "function",
        "function": {
            "name": "run_python",
            "description": "在本地执行 Python 代码（仅含标准库，无 pandas），返回 print 输出或报错信息。",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "string", "description": "要执行的完整 Python 代码"}
                },
                "required": ["code"],
            },
        },
    }
]


def run_agent(user_prompt: str, max_steps: int = 8):
    messages = [{"role": "user", "content": user_prompt}]
    save_trace({"step": 0, "role": "user", "data": user_prompt})

    for step in range(1, max_steps + 1):
        print(f"\n--- 第 {step} 轮 ---")
        res = client.chat.completions.create(
            model="gemini-3.5-flash-lite",
            messages=messages,
            tools=tools,
        )
        msg = res.choices[0].message
        messages.append(msg)
        save_trace({"step": step, "role": "assistant", "data": msg.model_dump()})

        if not msg.tool_calls:
            print("\n=== 最终回答 ===")
            print(msg.content)
            return

        for tc in msg.tool_calls:
            args = json.loads(tc.function.arguments)
            print(f"[模型写的 Python 代码]\n{args['code']}\n")

            result = (
                run_python(args["code"])
                if tc.function.name == "run_python"
                else f"未知工具: {tc.function.name}"
            )
            print(f"[执行结果（前300字预览）]\n{result[:300]}")

            tool_msg = {"role": "tool", "tool_call_id": tc.id, "content": result}
            messages.append(tool_msg)
            save_trace({"step": step, "role": "tool", "data": tool_msg})

    print(f"\n[熔断触发] 超过最大步数 {max_steps} 轮，强制停止！")


if __name__ == "__main__":
    question = input("请输入你想分析的任务（直接回车默认分析 big_sales.csv）: ").strip()
    if not question:
        question = "分析 docs/big_sales.csv 里各品类的总销售额和占比。"
    run_agent(question)