"""PDF 转换工具统一入口：先选路径，再选 PDF，再选转换模式。"""

import sys
from pathlib import Path

from function import pdf_to_png, pdf_to_txt

BASE_DIR = Path(__file__).parent
DEFAULT_PNG_DIR = BASE_DIR / "png"
DEFAULT_TXT_DIR = BASE_DIR / "txt"


def ask_path(prompt: str, default: Path) -> Path:
    raw = input(f"{prompt} [默认: {default}]: ").strip()
    return Path(raw).expanduser() if raw else default


def find_pdf_dirs(root: Path) -> list[Path]:
    """递归找出 root 下所有含 PDF 的目录（按相对路径排序）。"""
    dirs = {pdf.parent for pdf in root.rglob("*.pdf")}
    return sorted(dirs, key=lambda d: str(d.relative_to(root)))


def pick_pdf_dir(root: Path) -> Path:
    dirs = find_pdf_dirs(root)
    if not dirs:
        print(f"在 {root} 及其子目录中找不到任何 PDF 文件。")
        sys.exit(1)
    if len(dirs) == 1:
        rel = dirs[0].relative_to(root) if dirs[0] != root else Path(".")
        print(f"自动使用唯一含 PDF 的目录: {rel}/")
        return dirs[0]
    print(f"\n在 {root} 下找到 {len(dirs)} 个含 PDF 的目录：")
    for i, d in enumerate(dirs, 1):
        rel = d.relative_to(root) if d != root else Path(".")
        count = len(list(d.glob("*.pdf")))
        print(f"  [{i}] {rel}/  ({count} 个 PDF)")
    while True:
        choice = input(f"请选择编号 (1-{len(dirs)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(dirs):
            return dirs[int(choice) - 1]
        print("输入无效，请重试。")


def pick_pdf(pdf_dir: Path) -> Path:
    pdfs = sorted(pdf_dir.glob("*.pdf"))
    if len(pdfs) == 1:
        print(f"使用唯一的 PDF: {pdfs[0].name}")
        return pdfs[0]
    print(f"\n在 {pdf_dir} 中找到 {len(pdfs)} 个 PDF：")
    for i, p in enumerate(pdfs, 1):
        print(f"  [{i}] {p.name}")
    while True:
        choice = input(f"请选择编号 (1-{len(pdfs)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(pdfs):
            return pdfs[int(choice) - 1]
        print("输入无效，请重试。")


def pick_mode() -> str:
    print("\n选择转换模式：")
    print("  [1] PDF → PNG")
    print("  [2] PDF → TXT")
    while True:
        choice = input("请选择编号 (1-2): ").strip()
        if choice == "1":
            return "png"
        if choice == "2":
            return "txt"
        print("输入无效，请重试。")


def main() -> None:
    print("=== PDF Converter ===")
    print(f"扫描根目录: {BASE_DIR}")
    pdf_dir = pick_pdf_dir(BASE_DIR)
    pdf_path = pick_pdf(pdf_dir)
    mode = pick_mode()

    if mode == "png":
        out_dir = ask_path("PNG 输出目录", DEFAULT_PNG_DIR)
        pdf_to_png.convert(pdf_path, out_dir)
    else:
        out_dir = ask_path("TXT 输出目录", DEFAULT_TXT_DIR)
        pdf_to_txt.convert(pdf_path, out_dir)


if __name__ == "__main__":
    main()
