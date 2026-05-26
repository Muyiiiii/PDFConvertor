"""PDF → PNG 转换功能。"""

from pathlib import Path

import pymupdf

DEFAULT_DPI = 200


def parse_pages(text: str, max_page: int):
    """把 '1,3,5-7' 这样的字符串解析成有序、去重的页码列表（从 1 开始）。"""
    pages = set()
    for part in text.replace(" ", "").split(","):
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            start, end = int(a), int(b)
            if start > end:
                start, end = end, start
            pages.update(range(start, end + 1))
        else:
            pages.add(int(part))
    valid = sorted(p for p in pages if 1 <= p <= max_page)
    invalid = sorted(p for p in pages if not (1 <= p <= max_page))
    return valid, invalid


def _ask_pages(total: int) -> list[int]:
    while True:
        raw = input("请输入要导出的页数（例如 1,3,5-7，留空表示全部）: ").strip()
        if not raw:
            return list(range(1, total + 1))
        pages, invalid = parse_pages(raw, total)
        if invalid:
            print(f"忽略超出范围的页码: {invalid}")
        if pages:
            return pages
        print("没有有效的页码，请重新输入。")


def convert(pdf_path: Path, out_dir: Path, dpi: int = DEFAULT_DPI) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(pdf_path)
    total = doc.page_count
    print(f"已加载 {pdf_path.name}，共 {total} 页。")

    pages = _ask_pages(total)

    matrix = pymupdf.Matrix(dpi / 72, dpi / 72)
    stem = pdf_path.stem
    width = len(str(total))
    for p in pages:
        pix = doc.load_page(p - 1).get_pixmap(matrix=matrix)
        out_path = out_dir / f"{stem}_p{p:0{width}d}.png"
        pix.save(out_path)
        print(f"已保存 {out_path.name}")

    doc.close()
    print(f"完成，共导出 {len(pages)} 页到 {out_dir}。")
