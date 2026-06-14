from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import PlainTextResponse
from pathlib import Path
import os

app = FastAPI(title="File Viewer API")

BASE_DIR = Path(os.path.expanduser("~"))  # 你可以改成你想允许访问的目录


def safe_path(path: str) -> Path:
    """限制只访问 BASE_DIR 子目录中的文件，避免目录遍历风险。"""
    target = (BASE_DIR / path).resolve()
    if not str(target).startswith(str(BASE_DIR.resolve())):
        raise HTTPException(status_code=403, detail="禁止访问此路径")
    return target


@app.get("/open", response_class=PlainTextResponse)
def open_file(path: str = Query(..., description="要打开的相对文件路径（相对于 BASE_DIR）")):
    file_path = safe_path(path)
    if not file_path.exists() or not file_path.is_file():
        raise HTTPException(status_code=404, detail="文件不存在")

    try:
        content = file_path.read_text(encoding="utf-8")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"读取文件失败: {exc}")

    return content


@app.get("/", response_class=PlainTextResponse)
def root():
    return "FastAPI 文件查看器：访问 /open?path=your_file.txt 来打开文件。" 
