"""PDF → TXT 转换功能。"""

import sys
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    print("缺少依赖,请先安装: pip install pypdf")
    sys.exit(1)


def _extract(pdf_path: Path) -> str:
    reader = PdfReader(str(pdf_path))
    parts = []
    total = len(reader.pages)
    for i, page in enumerate(reader.pages, 1):
        print(f"  解析第 {i}/{total} 页...", end="\r")
        text = page.extract_text() or ""
        parts.append(text)
    print()
    return "\n\n".join(parts)


def convert(pdf_path: Path, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{pdf_path.stem}.txt"

    if out_path.exists():
        ans = input(f"\n输出文件已存在: {out_path.name}\n是否覆盖? [y/N]: ").strip().lower()
        if ans not in {"y", "yes"}:
            print("已取消。")
            return

    print(f"\n开始处理: {pdf_path.name}")
    text = _extract(pdf_path)

    out_path.write_text(text, encoding="utf-8")
    print(f"完成 ✓ 输出: {out_path}  ({len(text):,} 字符)")
