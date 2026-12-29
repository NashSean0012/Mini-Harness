import subprocess
import sys
from context import truncate_output  # 从同目录下的 context.py 导入函数


def run_python(code: str, timeout: int = 5) -> str:
    """在受限子进程中执行 Python 代码，带超时强杀与输出截断。"""
    try:
        proc = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        if proc.returncode == 0:
            raw = proc.stdout.strip() or "(代码执行成功，但没有 print 输出)"
        else:
            raw = f"代码报错：\n{proc.stderr.strip()}"
        return truncate_output(raw)
    except subprocess.TimeoutExpired:
        return f"报错：代码执行超过 {timeout} 秒超时，已被强制终止！"