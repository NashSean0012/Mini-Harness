# mini-harness

一个从 0 手写的极简 Python Agent Runtime（Data Agent 场景），用于拆解 `Model + Harness = Agent` 的核心机制。

## 架构分层（`mini-harness/`）
- `loop.py`：核心 `Agent Loop`、工具调度与最大步数熔断
- `sandbox.py`：基于 `subprocess` 的受限代码执行与超时强杀
- `context.py`：工具超长输出掐头留尾截断，防止撑爆上下文
- `trace.py`：每轮对话与工具执行的 `JSONL` 追加式日志落盘

## 快速运行
1. `python3 -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `cp .env.example .env`（填入你的 API Key）
4. `python step5/loop.py`
END_README