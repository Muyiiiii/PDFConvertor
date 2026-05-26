# PDF2PNG

一个简单的命令行小工具，把 PDF 文件中指定的页面导出成 PNG 图片。

## 目录结构

```
PDF2PNG/
├── pdf2png.py      # 主脚本
├── pdf/            # 放入待处理的 PDF 文件
└── png/            # 导出的 PNG 图片会保存在这里
```

## 依赖

- Python 3.8+
- [PyMuPDF](https://pymupdf.readthedocs.io/)

安装依赖：

```bash
pip install pymupdf
```

## 使用方法

1. 将待处理的 PDF 文件放入 `pdf/` 文件夹。
2. 运行脚本：

   ```bash
   python3 pdf2png.py
   ```

3. 如果 `pdf/` 中有多个 PDF，根据提示输入编号进行选择。
4. 根据提示输入要导出的页数。

### 页数输入格式

| 输入       | 含义                       |
| ---------- | -------------------------- |
| `3`        | 仅第 3 页                  |
| `1,3,5`    | 第 1、3、5 页              |
| `5-10`     | 第 5 到第 10 页（含两端）  |
| `1,3,5-7`  | 第 1、3、5、6、7 页        |
| 直接回车   | 导出全部页面               |

超出 PDF 总页数的页码会被自动忽略，并在控制台给出提示。

## 输出说明

- 文件名格式：`<原 PDF 文件名>_p<页码>.png`，例如 `report_p03.png`。
- 页码会根据 PDF 总页数自动补零，方便按文件名排序。
- 默认分辨率为 200 DPI，可在 `pdf2png.py` 顶部修改 `DPI` 常量进行调整。

## 示例

```text
$ python3 pdf2png.py
已加载 report.pdf，共 12 页。
请输入要导出的页数（例如 1,3,5-7，留空表示全部）: 1,3,5-7
已保存 png/report_p01.png
已保存 png/report_p03.png
已保存 png/report_p05.png
已保存 png/report_p06.png
已保存 png/report_p07.png
完成，共导出 5 页到 .../PDF2PNG/png。
```
