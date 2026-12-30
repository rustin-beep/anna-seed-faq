const DATA = __DATA__;
const CATS = __CATS__;
let curCat = "全部";
const qEl = document.getElementById("q");
const chipsEl = document.getElementById("chips");
const listEl = document.getElementById("list");
const metaEl = document.getElementById("meta");
document.getElementById("total").textContent = DATA.length;
const SPECIAL = ["今日新增", "最近更新"];
function inCat(d, c){
  if(c === "全部") return true;
  if(c === "今日新增") return !!d.new;
  if(c === "最近更新") return !!d.upd;
  return d.cat === c;
}
["全部", ...SPECIAL, ...CATS.slice(1)].forEach(c => {
  const b = document.createElement("span");
  b.className = "chip" + (c === curCat ? " on" : "");
  b.textContent = c + (c === "全部" ? "" : " (" + DATA.filter(d => inCat(d, c)).length + ")");
  b.onclick = () => { curCat = c; [...chipsEl.children].forEach(x => x.classList.remove("on")); b.classList.add("on"); render(); };
  chipsEl.appendChild(b);
});
function esc(s){ return s.replace(/[&<>"]/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m])); }
function hl(text, tokens){
  let out = esc(text);
  tokens.forEach(t => { if(!t) return; const re = new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'), 'gi'); out = out.replace(re, m => '<mark>'+m+'</mark>'); });
  return out;
}
let curRows = [];
function cardText(d){
  let t = d.q + "\n\n" + d.a;
  if(d.l && d.l.length) t += "\n\n" + d.l.map(x => x[0] + " " + x[1]).join("\n");
  return t;
}
function copyText(t){
  if(navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(t);
  return new Promise((res, rej) => {
    const ta = document.createElement("textarea");
    ta.value = t;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    const ok = document.execCommand("copy");
    ta.remove();
    ok ? res() : rej(new Error("copy failed"));
  });
}
listEl.addEventListener("click", e => {
  const btn = e.target.closest(".copy");
  if(!btn) return;
  const d = curRows[+btn.dataset.i];
  if(!d) return;
  copyText(cardText(d)).then(() => {
    btn.textContent = "已复制";
    clearTimeout(btn._t);
    btn._t = setTimeout(() => { btn.textContent = "复制"; }, 1200);
  }).catch(() => {
    btn.textContent = "复制失败";
    clearTimeout(btn._t);
    btn._t = setTimeout(() => { btn.textContent = "复制"; }, 1200);
  });
});
function render(){
  const q = qEl.value.trim().toLowerCase();
  const tokens = q ? q.split(/\s+/).filter(Boolean) : [];
  let rows = DATA.filter(d => inCat(d, curCat));
  if(tokens.length) rows = rows.filter(d => { const hay = (d.q + " " + d.a + " " + d.cat).toLowerCase(); return tokens.every(t => hay.includes(t)); });
  metaEl.textContent = "显示 " + rows.length + " / " + DATA.length + " 条" + (q ? "（搜索：" + q + "）" : "");
  curRows = rows;
  listEl.innerHTML = rows.map((d, i) => {
    const links = (d.l && d.l.length) ? '<div class="links">' + d.l.map(x => '<a href="'+esc(x[1])+'" target="_blank" rel="noopener">'+esc(x[0])+'</a>').join("") + '</div>' : '';
    const badge = (d.new ? '<span class="tag new">新增</span>' : '') + (d.upd ? '<span class="tag upd">更新</span>' : '');
    return '<div class="card"><button class="copy" type="button" data-i="'+i+'" title="复制这条问答">复制</button><div class="q"><span class="tag">'+esc(d.cat)+'</span>'+badge+hl(d.q, tokens)+'</div><p class="a">'+hl(d.a, tokens)+'</p>'+links+'</div>';
  }).join("") || '<div class="meta">没有匹配的条目，换个关键词试试。</div>';
}
qEl.addEventListener("input", render);
render();
