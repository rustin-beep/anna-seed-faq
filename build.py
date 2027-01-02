# -*- coding: utf-8 -*-
import json, os, sys

sys.stdout.reconfigure(encoding="utf-8")

BAIDU_TONGJI_KEY = "17932d0658cf55f80bdfb884739f1ec6"


def baidu_snippet():
    if not BAIDU_TONGJI_KEY:
        return ""
    key = BAIDU_TONGJI_KEY
    return (
        """<script>
var _hmt = _hmt || [];
(function() {
  var hm = document.createElement("script");
  hm.src = "https://hm.baidu.com/hm.js?%s";
  var s = document.getElementsByTagName("script")[0];
  s.parentNode.insertBefore(hm, s);
})();
</script>
"""
        % key
    )


base_dir = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(base_dir, "data.json"), encoding="utf-8") as f:
    data = json.load(f)

with open(os.path.join(base_dir, "app.js"), encoding="utf-8") as f:
    app_js = f.read().rstrip("\n")

cats = ["全部"] + sorted(set(d["cat"] for d in data))

html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Anna's Archive 做种常见问题 · 索引</title>
__ANALYTICS__
<style>
:root{--bg:#0f1115;--card:#171a21;--fg:#e6e8ee;--dim:#9aa3b2;--acc:#4f8cff;--line:#262b36}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.65 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif}
header{padding:26px 18px 10px;max-width:960px;margin:0 auto}
.newyear{position:relative;margin:0 0 16px;padding:9px 34px 9px 14px;border:1px solid #5c2a2e;border-radius:10px;background:linear-gradient(90deg,#3a1216,#2b1a10);color:#ffd27a;font-size:13px;text-align:center;letter-spacing:.5px}
.newyear b{color:#ffb347}
.newyear .ny-close{position:absolute;top:50%;right:10px;transform:translateY(-50%);cursor:pointer;color:#c9a97a;font-size:16px;line-height:1;padding:2px 4px}
.newyear .ny-close:hover{color:#fff}
h1{font-size:22px;margin:0 0 6px}
.sub{color:var(--dim);font-size:13px}
.sub a{color:var(--acc)}
.searchbox{position:sticky;top:0;z-index:5;background:var(--bg);padding:12px 18px;border-bottom:1px solid var(--line)}
.wrap{max-width:960px;margin:0 auto}
input#q{width:100%;padding:12px 14px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--fg);font-size:16px;outline:none}
input#q:focus{border-color:var(--acc)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 0}
.chip{padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--dim);cursor:pointer;font-size:13px}
.chip.on{background:var(--acc);border-color:var(--acc);color:#fff}
main{max-width:960px;margin:0 auto;padding:8px 18px 60px}
.meta{color:var(--dim);font-size:12px;margin:12px 0}
.card{position:relative;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:10px 0}
.copy{position:absolute;top:10px;right:10px;padding:3px 9px;font-size:12px;line-height:1.5;border:1px solid var(--line);border-radius:6px;background:transparent;color:var(--dim);cursor:pointer}
.copy:hover{border-color:var(--acc);color:var(--acc)}
.q{font-weight:700;font-size:16px;margin:0 0 6px;padding-right:52px}
.q .tag{font-size:11px;font-weight:400;color:var(--acc);border:1px solid var(--acc);border-radius:6px;padding:1px 6px;margin-right:6px;vertical-align:2px}
.q .tag.new{color:#ff7b72;border-color:#ff7b72}
.q .tag.upd{color:#e3b341;border-color:#e3b341}
.a{color:#cfd5e2;margin:0;white-space:pre-wrap}
.a table{border-collapse:collapse;width:100%;margin:8px 0;font-size:13px;white-space:normal}
.a th,.a td{border:1px solid var(--line);padding:5px 8px;text-align:left;vertical-align:top}
.a th{color:var(--fg);background:#1e2230}
.a strong{color:var(--fg)}
.a code{font-family:Consolas,Menlo,monospace;font-size:12px;background:#232838;border-radius:4px;padding:1px 4px}
.links{margin-top:8px;font-size:13px}
.links a{color:var(--acc);text-decoration:none;margin-right:12px}
.links a:hover{text-decoration:underline}
mark{background:#3a2f00;color:#ffd54f;border-radius:3px;padding:0 2px}
.tutorials{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 0}
.tut{flex:1 1 240px;display:block;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px;color:var(--fg)}
.tut a{text-decoration:none;color:var(--fg);display:block}
.tut b{display:block;font-size:14px;margin-bottom:4px}
.tut span{color:var(--dim);font-size:12px}
.tut .tut-qq{color:var(--acc);font-size:12px;display:inline-block;margin-top:4px}
.tut .tut-qq:hover{text-decoration:underline}
.tut:hover{border-color:var(--acc)}
footer{max-width:960px;margin:0 auto;padding:0 18px 40px;color:var(--dim);font-size:12px}
footer a{color:var(--acc)}
</style>
</head>
<body>
<header>
  <div class="newyear">🎆 新年快乐，愿每本书都有人保存，握在自己手里。 <span class="ny-close" title="关闭" onclick="this.parentNode.remove()">×</span></div>
  <h1>Anna's Archive 做种 · 常见问题索引</h1>
  <div class="sub">来自实际做种排查与社区高频重复问答 · 共 <span id="total"></span> 条 · 离线可用</div>
  <div class="sub">本网站的地址放在这里（<a href="https://github.com/rustin-beep/anna-seed-faq" target="_blank" rel="noopener">https://github.com/rustin-beep/anna-seed-faq</a>），供审计和提出建议。</div>
  <div class="tutorials">
    <div class="tut"><a href="tutorial-group-seed.html"><b>📘 教程一 · 安娜的档案做种教程</b><span>群内文档：选种原则、qBitterrent 导入、做种注意事项</span></a><a class="tut-qq" href="https://docs.qq.com/doc/DZmxIZWFyV3pGWnJC" target="_blank" rel="noopener">腾讯文档原版 ↗</a></div>
    <div class="tut"><a href="tutorial-group-qa.html"><b>📗 教程二 · 常见QA，常见答疑</b><span>群内文档：做种基础科普、选种原则、Trackers、反吸血</span></a><a class="tut-qq" href="https://docs.qq.com/doc/DZnhkeVNtV3F4S0hX" target="_blank" rel="noopener">腾讯文档原版 ↗</a></div>
    <a class="tut" href="tutorial.html"><b>📷 教程三 · PBH + Web UI 图文教程</b><span>一步一步教你开启反吸血工具 PBH，以及在浏览器里查看自己有没有被吸血。</span></a>
    <a class="tut" href="tutorial-netdisk.html"><b>☁️ 教程四 · 网盘救死种与提交</b><span>群里聊出来的做法：只捞死种、云添加成功后再分享（不设密码/永久有效），交到 map 或 issue</span></a>
  </div>
</header>
<div class="searchbox"><div class="wrap">
  <input id="q" type="search" placeholder="搜索：tracker / 预分配 / 为什么没速度 / 认领 / PBH …" autocomplete="off">
  <div class="chips" id="chips"></div>
</div></div>
<main>
  <div class="meta" id="meta"></div>
  <div id="list"></div>
</main>
<footer>本页为社区经验整理，非官方。链接指向外部站点；请自行判断合规风险。数据时间：2026-12。<br><a href="llms.txt">给 AI 助手 / agent 的阅读须知（llms.txt）</a></footer>
<script>
__APP_JS__
</script>
</body>
</html>
"""

html = (
    html.replace("__APP_JS__", app_js)
    .replace("__DATA__", json.dumps(data, ensure_ascii=False))
    .replace("__CATS__", json.dumps(cats, ensure_ascii=False))
    .replace("__ANALYTICS__", baidu_snippet())
)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
open(out, "w", encoding="utf-8").write(html)
print(
    "written",
    out,
    os.path.getsize(out),
    "bytes,",
    len(data),
    "entries,",
    len(cats),
    "cats",
)
