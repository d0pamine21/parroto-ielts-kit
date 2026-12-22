"""Tạo trang web tĩnh theo dõi Parroto từ ket-qua.csv, lo-trinh.csv và cau-hinh.json.
Chạy: python3 build_static.py <thư mục chứa ket-qua.csv> <thư mục đầu ra> [file cau-hinh.json]
Đầu ra: index.html (một file, số liệu nằm sẵn trong file).
Thường không cần chạy tay, cap_nhat_tuan.py tự gọi file này.
"""
import csv, html, json, os, sys
from datetime import datetime

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # in được tiếng Việt cả khi Windows không dùng UTF-8

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else HERE
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "site")
CFG = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, "cau-hinh.json")
cfg = json.load(open(CFG, encoding="utf-8"))
bat_dau = datetime.strptime(cfg["ngay_bat_dau"], "%d/%m/%Y")
if bat_dau.weekday() != 0:
    raise SystemExit("ngay_bat_dau trong cau-hinh.json phải là Thứ Hai.")
kq = list(csv.DictReader(open(os.path.join(SRC, "ket-qua.csv"), encoding="utf-8")))
lt = list(csv.DictReader(open(os.path.join(HERE, "lo-trinh.csv"), encoding="utf-8")))
data = json.dumps({"kq": kq, "lt": lt, "gv": cfg["giao_vien"], "bd": [bat_dau.year, bat_dau.month - 1, bat_dau.day]},
                  ensure_ascii=False).replace("</", "<\\/")

HTML = r"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#262b52">
<title>Parroto __LOP__</title>
<style>
:root{--bg:#f6f4ee;--panel:#fff;--ink:#1b1e33;--muted:#62677f;--line:#e4e0d4;--navy:#262b52;--d:#2f3a8f;--s:#1f9e7f;--ref:#7a7f99;--sbtn:#11735b;--btn:#262b52;--sbtn-ink:#fff;--focus:#2f6fe4;--ok:#1e7a46;--okbg:#dcf2e5;--warn:#9a6200;--warnbg:#fff0d1;--bad:#b03a2e;--badbg:#fbe3df;--gold:#f2b33d}
@media (prefers-color-scheme:dark){:root{--bg:#12142a;--panel:#1b1e3a;--ink:#eceef8;--muted:#a3a8c4;--line:#2d3157;--navy:#0d0f22;--d:#8b96ff;--s:#3fd0a8;--ref:#8a8fb3;--sbtn:#3fd0a8;--btn:#3a46a8;--sbtn-ink:#0d1f1a;--focus:#8bb4ff;--okbg:#173a28;--ok:#7be0a8;--warnbg:#3d2f10;--warn:#ffcf70;--badbg:#3e1d1a;--bad:#ff9b8c}}
*{box-sizing:border-box;min-width:0}
html{-webkit-text-size-adjust:100%;touch-action:manipulation}
:focus-visible{outline:3px solid var(--focus);outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.top{background:var(--navy);color:#fff;padding:28px max(5vw,16px) 64px}
.top small{color:var(--gold);font-weight:700;letter-spacing:.04em}
.top h1{text-wrap:balance;margin:6px 0 6px;font-size:clamp(28px,6vw,44px);line-height:1.1}
.top p{margin:0;color:#d3d6f0;font-size:17px}
.top b{color:#fff}
main{max-width:1100px;margin:-44px auto 0;padding:0 max(5vw,16px) 40px;display:grid;gap:16px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:20px}
.card h2{margin:0 0 12px;font-size:19px}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}
@media (max-width:760px){.two{grid-template-columns:minmax(0,1fr)}}
.lessons{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
@media (max-width:600px){.lessons{grid-template-columns:minmax(0,1fr)}}
.lesson{border:1px solid var(--line);border-radius:12px;padding:14px}
.lesson .day,.note{color:var(--muted);font-size:14px}
.lesson .name{font-weight:650;margin:4px 0}
.lesson a{display:inline-flex;align-items:center;min-height:44px;margin:10px 10px 0 0;padding:0 18px;border-radius:999px;background:var(--btn);color:#fff;text-decoration:none;font-size:14px;font-weight:600}
.lesson a{transition:filter .15s,transform .1s}.lesson a:hover{filter:brightness(1.18)}.lesson a:active{transform:translateY(1px)}
.lesson a.s{background:var(--sbtn);color:var(--sbtn-ink)}
@media (prefers-reduced-motion:reduce){.lesson a{transition:none}}
select{font:inherit;padding:10px 12px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink);width:100%;max-width:320px;min-height:44px;margin-bottom:14px;cursor:pointer}
select:hover{border-color:var(--muted)}
.row{display:grid;grid-template-columns:90px minmax(0,1fr) auto;gap:10px;align-items:center;margin:10px 0}
.bar{position:relative;height:14px;border-radius:7px;background:var(--line)}
.bar i{position:absolute;left:0;top:0;bottom:0;border-radius:7px}
.bar b{position:absolute;top:-5px;bottom:-5px;width:2px;background:var(--ink)}
.num{font-variant-numeric:tabular-nums;white-space:nowrap}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}
.chip{font-size:13px;padding:3px 10px;border-radius:999px;border:1px solid;white-space:nowrap}
.c-ok{background:var(--okbg);color:var(--ok)}.c-warn{background:var(--warnbg);color:var(--warn)}.c-bad{background:var(--badbg);color:var(--bad)}
.fig{position:relative}
.fig svg{display:block;width:100%;height:240px}
.fig text{fill:var(--muted);font-size:12px}
.legend{display:flex;flex-wrap:wrap;gap:16px;font-size:13px;color:var(--muted);margin-top:6px}
.legend i{display:inline-block;width:14px;height:3px;margin-right:6px;vertical-align:middle}
.scroll{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{padding:9px 6px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}
th:nth-child(2),td:nth-child(2){text-align:left}
th{font-size:13px;color:var(--muted);font-weight:600}
td.mini{width:32%;min-width:80px}
.mini div{display:flex;height:10px;border-radius:5px;overflow:hidden;background:var(--line)}
tr.me td{background:color-mix(in srgb,var(--gold) 18%,transparent)}
.mchip,.short{display:none}
@media (max-width:600px){th.hide,td.hide,td.mini,th.mini,.long{display:none}.short{display:inline}td .mchip{display:inline-block;margin-top:4px}th,td{padding:9px 4px}td:nth-child(2){white-space:normal}.chip{font-size:12px;padding:2px 8px}}
@media (max-width:380px){.card{padding:16px 12px}th,td{padding:8px 3px}.chip{font-size:11.5px;padding:2px 6px}}
footer{color:var(--muted);font-size:13px;text-align:center;padding:8px 16px 28px}
</style></head><body>
<div class="top">
  <small>__LOP__ · PARROTO</small>
  <h1>Tiến độ Dictation &amp; Shadowing</h1>
  <p id="lead"></p>
</div>
<main>
  <section class="card"><h2 id="bt-title">Bài tuần này</h2><div class="lessons" id="bai"></div></section>
  <div class="two">
    <section class="card"><h2>Tiến độ của em</h2>
      <label for="chon" class="sr">Chọn tên em</label><select id="chon" name="ten" autocomplete="off"></select>
      <div id="me" aria-live="polite"></div></section>
    <section class="card"><h2>Số câu làm thêm mỗi tuần</h2>
      <div class="fig" id="fig" role="img" aria-label="Biểu đồ số câu làm thêm mỗi tuần"></div><p class="sr" id="fig-desc" aria-live="polite"></p>
      <div class="legend"><span><i style="background:none;border-top:3px dashed var(--ref);height:0"></i>Mục tiêu tuần</span><span><i style="background:var(--d);height:10px"></i>Dictation</span><span><i style="background:var(--s);height:10px"></i>Shadowing</span></div></section>
  </div>
  <section class="card"><h2 id="xh-title">Bảng tuần</h2>
    <div class="scroll"><table><caption class="sr" id="xh-cap">Kết quả tuần</caption><thead><tr><th scope="col">#</th><th scope="col">Học viên</th><th scope="col"><span class="long">Dictation</span><span class="short" aria-hidden="true">Dict.</span></th><th scope="col"><span class="long">Shadowing</span><span class="short" aria-hidden="true">Shad.</span></th><th scope="col" class="hide">Kết quả</th><th scope="col" class="hide">Tuần đạt</th><th scope="col" class="mini"><span class="sr">Tiến độ</span></th></tr></thead><tbody id="xh"></tbody></table></div>
    <p class="note">Mỗi tuần chỉ tính số câu em làm thêm trong tuần đó, so với mục tiêu tuần (số câu của 2 bài tuần đó). Vào học trễ vẫn đạt được từ tuần em bắt đầu. Đạt là đủ cả Dictation và Shadowing. Số câu lấy từ hồ sơ Parroto công khai, giáo viên cập nhật mỗi tuần.</p></section>
</main>
<footer id="foot"></footer>
<script id="data" type="application/json">__DATA__</script>
<script>
{
const D = JSON.parse(document.getElementById('data').textContent);
const kq = D.kq.map(r => ({...r, tuan:+r.tuan, dictation:+r.dictation, shadowing:+r.shadowing, td:+r.them_dictation, ts:+r.them_shadowing, md:+r.muc_tieu_dictation, ms:+r.muc_tieu_shadowing}));
const lt = D.lt.map(r => ({...r, tuan:+r.tuan, so_cau:+r.so_cau, moc_dictation:+r.moc_dictation, moc_shadowing:+r.moc_shadowing}));
const mt = w => { const a = lt.find(x => x.tuan === w), b = lt.find(x => x.tuan === w - 1); return a ? {d: a.moc_dictation - (b ? b.moc_dictation : 0), s: a.moc_shadowing - (b ? b.moc_shadowing : 0)} : {d: 0, s: 0}; };
const start = new Date(...D.bd);
const weekNow = Math.max(1, Math.min(16, Math.floor((Date.now() - start) / 864e5 / 7) + 1));
const el = (t, cls, txt) => { const e = document.createElement(t); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
const cls = k => k === 'Đạt' ? 'chip c-ok' : (k.indexOf('Thiếu') === 0 ? 'chip c-warn' : 'chip c-bad');

if (!kq.length) { document.getElementById('lead').textContent = 'Chưa có số liệu. Giáo viên sẽ cập nhật sau buổi kiểm tra đầu tiên.'; }
const lastWeek = kq.length ? Math.max(...kq.map(r => r.tuan)) : 0;
const lastRows = kq.filter(r => r.tuan === lastWeek);
// Sau khi cập nhật tuần n, phần Bài tuần chuyển sang bài tuần n+1
const baiWeek = Math.min(16, Math.max(weekNow, lastWeek + 1));
const baiStart = new Date(start.getTime() + (baiWeek - 1) * 7 * 864e5);
const dm = d => String(d.getDate()).padStart(2, '0') + '/' + String(d.getMonth() + 1).padStart(2, '0');
const lead = document.getElementById('lead');
if (lastRows.length) lead.append('Hết tuần ', el('b', null, String(lastWeek)), ', ', el('b', null, String(lastRows.filter(r => r.ket_qua === 'Đạt').length)), ' trên ', el('b', null, String(lastRows.length)), ' bạn đạt mục tiêu tuần: ', el('b', null, String(lastRows[0].md)), ' câu Dictation và ', el('b', null, String(lastRows[0].ms)), ' câu Shadowing làm thêm trong tuần.');
document.getElementById('foot').textContent = (lastRows.length ? 'Cập nhật ngày ' + lastRows[0].ngay_lay_so + ' · ' : '') + D.gv;

document.getElementById('bt-title').textContent = 'Bài tuần ' + baiWeek + (baiWeek > weekNow ? ' (bắt đầu Thứ Hai ' + dm(baiStart) + ')' : '');
const bai = document.getElementById('bai');
lt.filter(r => r.tuan === baiWeek).forEach(r => {
  const b = el('div', 'lesson');
  b.append(el('div', 'day', r.ngay + ' · Dictation ' + r.che_do + ', ' + r.toc_do), el('div', 'name', r.ten), el('div', 'day', r.cap + ', ' + r.do_dai + ', ' + r.so_cau + ' câu'));
  [['Dictation', r.link_dictation, ''], ['Shadowing', r.link_shadowing, 's']].forEach(([t, u, c]) => { if (/^https:\/\//.test(u)) { const a = el('a', c, 'Mở ' + t); a.append(el('span', 'sr', ' (mở tab mới, bài ' + r.ten + ')')); a.href = u; a.target = '_blank'; a.rel = 'noopener'; b.append(a); } });
  bai.append(b);
});

const by = {};
kq.forEach(r => (by[r.hoc_vien] = by[r.hoc_vien] || []).push(r));
const board = Object.keys(by).map(hv => { const rows = by[hv].sort((a, b) => a.tuan - b.tuan), l = rows[rows.length - 1];
  return {hv, rows, l, tong: l.dictation + l.shadowing, dat: rows.filter(r => r.ket_qua === 'Đạt').length}; }).sort((a, b) => a.hv.localeCompare(b.hv, 'vi'));
const rank = {'Đạt': 0, 'Thiếu Shadowing': 1, 'Thiếu Dictation': 1, 'Chưa đạt': 2};
const tuanRows = lastRows.slice().sort((a, b) => rank[a.ket_qua] - rank[b.ket_qua] || (Math.min(b.td / b.md, 1) + Math.min(b.ts / b.ms, 1)) - (Math.min(a.td / a.md, 1) + Math.min(a.ts / a.ms, 1)) || a.hoc_vien.localeCompare(b.hoc_vien, 'vi'));

let chosen = new URLSearchParams(location.search).get('ten') || ''; if (!chosen) try { chosen = localStorage.getItem('pr-ten') || ''; } catch (e) {}
const sel = document.getElementById('chon');
sel.append(new Option('Chọn tên em', ''), ...board.map(b => b.hv).sort((a, b) => a.localeCompare(b, 'vi')).map(n => new Option(n, n)));
if (by[chosen]) sel.value = chosen; else chosen = '';
sel.onchange = () => { chosen = sel.value; try { localStorage.setItem('pr-ten', chosen); } catch (e) {} try { const u = new URL(location.href); if (chosen) u.searchParams.set('ten', chosen); else u.searchParams.delete('ten'); history.replaceState(null, '', u); } catch (e) {} drawMe(); drawFig(); drawBoard(); };

function drawMe() {
  const box = document.getElementById('me'); box.replaceChildren();
  if (!chosen) { box.append(el('p', 'note', 'Chọn tên để xem số câu em làm thêm mỗi tuần so với mục tiêu tuần.')); return; }
  const b = board.find(x => x.hv === chosen), l = b.l;
  box.append(el('p', 'note', 'Tuần ' + l.tuan + ' (lấy số ngày ' + l.ngay_lay_so + '): ' + l.ket_qua + '. Số câu làm thêm trong tuần / mục tiêu tuần:'));
  [['Dictation', Math.max(0, l.td), l.md, 'var(--d)'], ['Shadowing', Math.max(0, l.ts), l.ms, 'var(--s)']].forEach(([lab, v, m, col]) => {
    const max = Math.max(v, m) * 1.1 || 1, row = el('div', 'row'), bar = el('div', 'bar'), f = el('i'), mk = el('b');
    f.style.width = (v / max * 100) + '%'; f.style.background = col; mk.style.left = (m / max * 100) + '%';
    bar.append(f, mk); row.append(el('span', null, lab), bar, el('span', 'num', v + ' / ' + m)); box.append(row);
  });
  const chips = el('div', 'chips'); b.rows.forEach(r => chips.append(el('span', cls(r.ket_qua), 'Tuần ' + r.tuan + ': ' + r.ket_qua))); box.append(chips);
  const nx = mt(baiWeek), dt = Math.max(0, l.md - l.td), st = Math.max(0, l.ms - l.ts);
  box.append(el('p', 'note', (dt + st === 0 ? 'Tuần ' + l.tuan + ' em đủ mục tiêu. ' : 'Tuần ' + l.tuan + ' em còn thiếu ' + [dt ? dt + ' câu Dictation' : '', st ? st + ' câu Shadowing' : ''].filter(Boolean).join(' và ') + '. Không sao, tuần mới tính lại từ đầu. ')
    + (baiWeek > l.tuan ? 'Mục tiêu tuần ' + baiWeek + ': ' + nx.d + ' câu Dictation và ' + nx.s + ' câu Shadowing.' : '')
    + ' Tổng từ đầu khóa: ' + l.dictation + ' Dictation, ' + l.shadowing + ' Shadowing.'));
}

function drawFig() {
  const box = document.getElementById('fig'), W = box.clientWidth || 320, H = 240, m = {l: 36, r: 8, t: 22, b: 26};
  const wk = Math.max(lastWeek, baiWeek);
  const weeks = []; for (let w = Math.max(1, wk - 7); w <= wk; w++) weeks.push(w);
  const mine = chosen ? Object.fromEntries(by[chosen].map(r => [r.tuan, r])) : {};
  const ymax = Math.max(...weeks.map(w => Math.max(mt(w).d, mt(w).s)), ...Object.values(mine).map(r => Math.max(r.td, r.ts)), 10) * 1.12;
  const step = [10, 20, 25, 50, 100, 200, 250, 500].find(t => t * 4 >= ymax) || 1000, nice = step * 4;
  const gw = (W - m.l - m.r) / weeks.length, bw = Math.min(22, gw * 0.3);
  const y = v => H - m.b - Math.max(0, v) / nice * (H - m.t - m.b);
  const ns = 'http://www.w3.org/2000/svg', mk = (t, a) => { const e = document.createElementNS(ns, t); for (const k in a) e.setAttribute(k, a[k]); return e; };
  const svg = mk('svg', {viewBox: '0 0 ' + W + ' ' + H, 'aria-hidden': 'true', focusable: 'false'});
  document.getElementById('fig-desc').textContent = chosen ? chosen + ': ' + weeks.filter(w => mine[w]).map(w => 'tuần ' + w + ' Dictation ' + Math.max(0, mine[w].td) + ' trên ' + mt(w).d + ', Shadowing ' + Math.max(0, mine[w].ts) + ' trên ' + mt(w).s).join('. ') : 'Chọn tên để xem số câu của em.';
  for (let i = 0; i <= 4; i++) { const v = step * i; svg.append(mk('line', {x1: m.l, x2: W - m.r, y1: y(v), y2: y(v), stroke: 'var(--line)'})); const t = mk('text', {x: m.l - 6, y: y(v) + 4, 'text-anchor': 'end'}); t.textContent = Math.round(v); svg.append(t); }
  weeks.forEach((w, i) => {
    const cx = m.l + gw * (i + 0.5), g = mt(w), r = mine[w];
    const t = mk('text', {x: cx, y: H - 6, 'text-anchor': 'middle'}); t.textContent = 'T' + w; svg.append(t);
    [['td', g.d, 'var(--d)', -1], ['ts', g.s, 'var(--s)', 1]].forEach(([f, goal, col, side]) => {
      const x0 = cx + (side < 0 ? -bw - 1 : 1);
      if (r) { const v = Math.max(0, r[f]); svg.append(mk('rect', {x: x0, y: y(v), width: bw, height: H - m.b - y(v), rx: 3, fill: col}));
        if (gw > 34) { const tt = mk('text', {x: x0 + bw / 2, y: y(v) - 4, 'text-anchor': 'middle', style: 'fill:' + col + ';font-weight:700;font-size:11px'}); tt.textContent = v; svg.append(tt); } }
      svg.append(mk('line', {x1: x0 - 2, x2: x0 + bw + 2, y1: y(goal), y2: y(goal), stroke: 'var(--ref)', 'stroke-width': 3, 'stroke-dasharray': '5 2'}));
    });
  });
  if (!chosen) { const t = mk('text', {x: W / 2, y: m.t - 6, 'text-anchor': 'middle'}); t.textContent = 'Chọn tên để xem cột của em'; svg.append(t); }
  box.replaceChildren(svg);
}

function drawBoard() {
  document.getElementById('xh-title').textContent = 'Bảng tuần ' + lastWeek + ' (số câu làm thêm trong tuần)'; document.getElementById('xh-cap').textContent = 'Kết quả tuần ' + lastWeek + ', số câu làm thêm trên mục tiêu tuần';
  const tb = document.getElementById('xh'); tb.replaceChildren();
  tuanRows.forEach((r, i) => {
    const tr = tb.insertRow(); if (r.hoc_vien === chosen) { tr.className = 'me'; tr.setAttribute('aria-current', 'true'); }
    tr.insertCell().textContent = String(i + 1);
    const nm = tr.insertCell(); nm.append(el('div', null, r.hoc_vien)); const mc = el('span', cls(r.ket_qua) + ' mchip', r.ket_qua); nm.append(mc);
    [Math.max(0, r.td) + '/' + r.md, Math.max(0, r.ts) + '/' + r.ms].forEach(v => tr.insertCell().textContent = v);
    const kc = tr.insertCell(); kc.className = 'hide'; kc.append(el('span', cls(r.ket_qua), r.ket_qua));
    const cd = tr.insertCell(); cd.className = 'hide'; cd.textContent = String(by[r.hoc_vien].filter(x => x.ket_qua === 'Đạt').length);
    const c = tr.insertCell(); c.className = 'mini'; const d = el('div'); d.setAttribute('aria-hidden', 'true');
    [[r.td, r.md, 'var(--d)'], [r.ts, r.ms, 'var(--s)']].forEach(([v, g, col]) => { const s = el('span'); s.style.width = (Math.min(1, Math.max(0, v) / g) * 50) + '%'; s.style.background = col; d.append(s); });
    c.append(d);
  });
}
drawMe(); drawFig(); drawBoard();
let rt; new ResizeObserver(() => { clearTimeout(rt); rt = setTimeout(drawFig, 80); }).observe(document.getElementById('fig'));
}
</script>
</body></html>
"""
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(HTML.replace("__LOP__", html.escape(cfg["ten_trang"])).replace("__DATA__", data))
print("ok", os.path.join(OUT, "index.html"))
