def truncate_output(text: str, max_chars: int = 2000) -> str:
    """工具输出过长时掐头留尾，防止撑爆模型上下文。"""
    if len(text) <= max_chars:
        return text
    head = text[:1000]
    tail = text[-1000:]
    omitted = len(text) - 2000
    return (
        f"{head}\n\n"
        f"... [已省略 {omitted} 个字符：输出过长，请写聚合/统计代码，不要直接打印全表] ...\n\n"
        f"{tail}"
    )