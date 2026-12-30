# -*- coding: utf-8 -*-
import zipfile, re, sys, html, os

sys.stdout.reconfigure(encoding="utf-8")

from build import baidu_snippet  # 复用 build.py 顶部的 BAIDU_TONGJI_KEY（导入时会顺便重建 index.html）

def docx_paras(path):
    z = zipfile.ZipFile(path)
    x = z.read("word/document.xml").decode("utf8")
    paras = re.findall(r"<w:p[ >].*?</w:p>", x, re.S)
    out = []
    for p in paras:
        t = "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))
        t = html.unescape(t).strip()
        if t:
            out.append(t)
    return out

STYLE = """<style>
:root{--bg:#0f1115;--card:#171a21;--fg:#e6e8ee;--dim:#9aa3b2;--acc:#4f8cff;--line:#262b36}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.7 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif}
header{padding:24px 18px 6px;max-width:900px;margin:0 auto}
h1{font-size:21px;margin:0 0 6px}
h2{font-size:17px;margin:24px 0 8px;border-left:3px solid var(--acc);padding-left:10px}
h3{font-size:15px;margin:18px 0 6px;color:#cfd5e2}
.sub{color:var(--dim);font-size:13px}
.back{display:inline-block;margin:8px 0;color:var(--acc);text-decoration:none;font-size:14px}
main{max-width:900px;margin:0 auto;padding:0 18px 60px}
p{margin:8px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin:12px 0}
a{color:var(--acc)}
footer{max-width:900px;margin:0 auto;padding:0 18px 36px;color:var(--dim);font-size:12px}
</style>"""

def is_heading(t):
    if re.match(r"^[一二三四五六七八九十]+、", t): return "h2"
    if re.match(r"^[0-9]+[、.．]\s*\S", t) and len(t) < 40: return "h2"
    if len(t) < 24 and (t.endswith("：") or t.endswith(":")): return "h2"
    if t in ("常见QA，常见答疑",): return "h2"
    if len(t) < 20 and re.match(r"^[（(]?[0-9]+[）)]", t): return "h3"
    return "p"

def build(src, out, title, note, qqdoc):
    paras = docx_paras(src)
    body = []
    for i, t in enumerate(paras):
        if i == 0:
            continue
        if re.search(r"群号", t):
            continue
        tag = is_heading(t)
        body.append(f"<{tag}>{html.escape(t)}</{tag}>")
    h = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>{baidu_snippet()}{STYLE}</head>
<body>
<header><a class="back" href="index.html">← 返回 FAQ 索引</a>
<h1>{html.escape(paras[0])}</h1><div class="sub">{html.escape(note)} · <a href="{qqdoc}">腾讯文档原版</a></div></header>
<main><div class="card">{''.join(body)}</div></main>
<footer>内容来自社区文档（腾讯文档导出 docx 的文字），仅作学习使用。</footer>
</body></html>"""
    open(os.path.join(os.path.dirname(os.path.abspath(out)), out), "w", encoding="utf-8").write(h)
    print("written", out, len(h))

build(r"D:\下载\安娜的档案做种教程.docx", "tutorial-group-seed.html",
      "安娜的档案做种教程（群内文档）", "来源：社区文档《安娜的档案做种--参考宝宝巴士教程》（腾讯文档导出）",
      "https://docs.qq.com/doc/DZmxIZWFyV3pGWnJC")
build(r"D:\下载\常见QA，常见答疑.docx", "tutorial-group-qa.html",
      "常见QA，常见答疑（群内文档）", "来源：社区文档《常见QA，常见答疑》（腾讯文档导出）",
      "https://docs.qq.com/doc/DZnhkeVNtV3F4S0hX")
