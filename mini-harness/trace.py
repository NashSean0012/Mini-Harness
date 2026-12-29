import json


def save_trace(record: dict, path: str = "trace.jsonl"):
    """将每轮推理与工具调用结果追加写入 JSONL 日志。"""
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")