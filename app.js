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
function hlHtml(html, tokens){
  if(!tokens || !tokens.length) return html;
  return html.split(/(<[^>]+>)/).map((part, i) => {
    if(i % 2) return part;
    tokens.forEach(t => { if(!t) return; const re = new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'), 'gi'); part = part.replace(re, m => '<mark>'+m+'</mark>'); });
    return part;
  }).join("");
}
function inlineMd(s){
  let out = esc(s);
  out = out.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  out = out.replace(/`([^`]+)`/g, '<code>$1</code>');
  return out;
}
function hl(text, tokens){
  return hlHtml(inlineMd(text), tokens);
}
function isTableStart(lines, i){
  return lines[i].trim().indexOf("|") === 0 && i + 1 < lines.length && /^\s*\|?[\s:|-]+\|?\s*$/.test(lines[i + 1]) && lines[i + 1].indexOf("-") >= 0;
}
function tblCells(line){
  return line.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map(x => x.trim());
}
function mdToHtml(text, tokens){
  const lines = String(text).split("\n");
  let html = "", buf = [];
  function flush(){
    if(!buf.length) return;
    html += hlHtml(inlineMd(buf.join("\n")), tokens);
    buf = [];
  }
  for(let i = 0; i < lines.length; i++){
    if(isTableStart(lines, i)){
      flush();
      const head = tblCells(lines[i]); i += 2;
      const rows = [];
      while(i < lines.length && lines[i].trim().indexOf("|") === 0){ rows.push(tblCells(lines[i])); i++; }
      i--;
      html += '<table><thead><tr>' + head.map(c => '<th>' + hl(c, tokens) + '</th>').join("") + '</tr></thead><tbody>' +
        rows.map(r => '<tr>' + r.map(c => '<td>' + hl(c, tokens) + '</td>').join("") + '</tr>').join("") + '</tbody></table>';
    } else {
      buf.push(lines[i]);
    }
  }
  flush();
  return html;
}
function mdToPlain(text){
  const lines = String(text).split("\n");
  let out = [], i = 0;
  while(i < lines.length){
    if(isTableStart(lines, i)){
      out.push(tblCells(lines[i]).join(" | "));
      i += 2;
      while(i < lines.length && lines[i].trim().indexOf("|") === 0){ out.push(tblCells(lines[i]).join(" | ")); i++; }
    } else {
      out.push(lines[i]); i++;
    }
  }
  return out.join("\n").replace(/\*\*([^*]+)\*\*/g, "$1").replace(/`([^`]+)`/g, "$1");
}
let curRows = [];
function cardText(d){
  let t = d.q + "\n\n" + mdToPlain(d.a);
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
    return '<div class="card"><button class="copy" type="button" data-i="'+i+'" title="复制这条问答">复制</button><div class="q"><span class="tag">'+esc(d.cat)+'</span>'+badge+hl(d.q, tokens)+'</div><div class="a">'+mdToHtml(d.a, tokens)+'</div>'+links+'</div>';
  }).join("") || '<div class="meta">没有匹配的条目，换个关键词试试。</div>';
}
qEl.addEventListener("input", render);
render();
