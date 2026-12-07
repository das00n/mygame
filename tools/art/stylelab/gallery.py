"""단계 0 화풍 실험실 — 검토 갤러리. docs/design/ai-lab/manifest.json 을 읽어 docs/design/ai-lab/gallery.html 을 만든다.
그림은 상대 경로로 가리킨다(아티팩트로 낼 때 files 로 함께 올린다).
실행: python3 tools/art/stylelab/gallery.py
"""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
LAB = json.load(open(os.path.join(ROOT, 'tools/art/stylelab/lab.json'), encoding='utf-8'))
CARDS = {c['id']: c for c in json.load(open(os.path.join(ROOT, 'data/art/cards.json'), encoding='utf-8'))['cards']}
OUT = os.path.join(ROOT, 'docs/design/ai-lab')
man = json.load(open(os.path.join(OUT, 'manifest.json'), encoding='utf-8'))
items = [x for x in man['items'] if x.get('ok') and os.path.exists(os.path.join(OUT, x['file']))]
fails = [x for x in man['items'] if not x.get('ok')]
models = {}
for x in items:
    models[x['role']] = x['model']
targets = []
for t in LAB['targets']:
    name = CARDS[t['card']]['name'] + ' · ' + {'close': '근경', 'medium': '중경', 'wide': '원경', 'insert': '사물 근접', 'emblem': '상징'}.get(CARDS[t['card']]['framing'], '') if 'card' in t else t['brief']['subject']
    targets.append({'id': t['id'], 'name': name, 'input': f"_input/{t['id']}.png", 'tall': t['aspect'] == '3:4'})
data = {
    'styles': [{'id': s['id'], 'name': s['name']} for s in LAB['styles']],
    'targets': targets,
    'roles': [m['role'] for m in LAB['models'] if m['role'] in models],
    'models': models,
    'items': [{'f': x['file'], 't': x['target'], 's': x['style'], 'r': x['role'], 'v': x['variant']} for x in items],
}
cost = sum(x.get('estUsd') or 0 for x in items)
dates = sorted(x['date'][:10] for x in items) or ['—']

html = f"""<title>저승굿 화풍 실험실</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=IBM+Plex+Sans+KR:wght@400;600&display=swap">
<style>
/* 밤 작업실: 먹빛 바탕 위에 시안을 나란히 핀으로 꽂는다. 경고 띠만 붉다. 한 가지 어두운 화면으로 고정. */
:root {{
  --ink: #16130f; --ink-2: #201c17; --ink-3: #2c2721; --line: #3d362c;
  --paper: #ece3cf; --dim: #b4a993; --muted: #8b826e; --lamp: #e3a04a; --warn: #c8553d;
  --f-body: "Gowun Batang", serif; --f-ui: "IBM Plex Sans KR", system-ui, sans-serif;
  color-scheme: dark;
}}
html, body {{ background: var(--ink); color: var(--paper); }}
body {{ font-family: var(--f-body); line-height: 1.55; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 24px 64px; }}
.wrap {{ max-width: 1280px; margin: 0 auto; display: grid; gap: 22px; }}
h1 {{ font-weight: 700; font-size: clamp(26px, 3.4vw, 38px); margin: 0; text-wrap: balance; }}
.warn {{ font-family: var(--f-ui); font-size: 13px; color: var(--paper); background: color-mix(in srgb, var(--warn) 30%, var(--ink)); border: 1px solid var(--warn); border-radius: 4px; padding: 8px 12px; }}
.sub {{ font-family: var(--f-ui); font-size: 13px; color: var(--muted); margin: 6px 0 0; }}
.bar {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; font-family: var(--f-ui); font-size: 14px; }}
.bar .lab {{ color: var(--muted); font-size: 12px; margin-right: 2px; }}
.bar button {{ font: inherit; color: var(--paper); background: var(--ink-2); border: 1px solid var(--line); border-radius: 999px; padding: 5px 13px; cursor: pointer; }}
.bar button[aria-pressed="true"] {{ background: var(--lamp); color: var(--ink); border-color: var(--lamp); }}
button:focus-visible {{ outline: 2px solid var(--lamp); outline-offset: 2px; }}
.sep {{ width: 1px; height: 20px; background: var(--line); margin: 0 4px; }}
section.t {{ display: grid; gap: 10px; border-top: 1px solid var(--line); padding-top: 16px; }}
section.t h2 {{ margin: 0; font-size: 20px; display: flex; gap: 10px; align-items: baseline; flex-wrap: wrap; }}
section.t h2 small {{ font-family: var(--f-ui); font-size: 12px; color: var(--muted); font-weight: 400; }}
.grid {{ display: grid; gap: 10px; grid-template-columns: repeat(auto-fill, minmax(var(--cw, 300px), 1fr)); }}
.cell {{ display: grid; gap: 4px; min-width: 0; align-content: start; }}
.cell .cap {{ font-family: var(--f-ui); font-size: 12px; color: var(--dim); }}
.cell button.img {{ all: unset; cursor: zoom-in; display: block; background: #000; border-radius: 3px; overflow: hidden; }}
.cell img {{ display: block; width: 100%; height: auto; }}
.cell.input img {{ opacity: .85; }}
.cell.miss {{ font-family: var(--f-ui); font-size: 12px; color: var(--muted); border: 1px dashed var(--line); border-radius: 3px; padding: 10px; }}
/* 보기: 카드 크기(132) — 카드 틀 안 · 읽힘 시험(98×61 흑백) */
body[data-view="card"] .grid {{ --cw: 150px; }}
body[data-view="card"] .cell:not(.input) button.img {{ width: 132px; padding: 6px; background: linear-gradient(180deg,#ead592,#dcc076); border: 1px solid #a8893f; border-radius: 2px; }}
body[data-view="read"] .grid {{ --cw: 110px; }}
body[data-view="read"] .cell button.img {{ width: 98px; }}
body[data-view="read"] .cell img {{ filter: grayscale(1); }}
.tall body, .tall {{ }}
.lb {{ position: fixed; inset: 0; background: rgba(10,9,7,.95); display: grid; grid-template-rows: auto 1fr auto; z-index: 20; padding: calc(env(safe-area-inset-top, 0px) + 10px) max(16px, env(safe-area-inset-right, 0px)) calc(env(safe-area-inset-bottom, 0px) + 10px) max(16px, env(safe-area-inset-left, 0px)); gap: 8px; }}
.lb[hidden] {{ display: none !important; }}
.lb .t {{ font-family: var(--f-ui); font-size: 15px; display: flex; justify-content: space-between; gap: 12px; align-items: center; }}
.lb img {{ max-width: 100%; max-height: 100%; margin: auto; object-fit: contain; min-height: 0; }}
.lb .nav {{ display: flex; justify-content: center; gap: 10px; }}
.lb button {{ font: 14px var(--f-ui); color: var(--paper); background: var(--ink-2); border: 1px solid var(--line); border-radius: 999px; padding: 6px 16px; cursor: pointer; }}
footer {{ font-family: var(--f-ui); font-size: 12px; color: var(--muted); }}
</style>
<div class="wrap">
  <header>
    <h1>저승굿 화풍 실험실</h1>
    <p class="sub">코드 스케치와 삽화 지시서를 이미지 모델로 화풍 {len(LAB['styles'])}가지로 렌더한 단계 0 시안 · {len(items)}장 · 모델 {' / '.join(f'{r}: {m}' for r, m in models.items()) or '—'} · {dates[0]}{' ~ ' + dates[-1] if dates[-1] != dates[0] else ''} · 생성 비용 약 ${cost:.0f}(추정)</p>
  </header>
  <p class="warn">AI 시안 · 출시 금지 — 화풍을 고르기 위한 내부 검토용입니다. 게임 빌드 · 상점 자료 · 작가 의뢰 자료에 쓰지 않습니다(docs/14 §6.1).</p>
  <div class="bar" role="toolbar" aria-label="보기">
    <span class="lab">묶음</span>
    <button data-mode="target" aria-pressed="true">대상별 (화풍 비교)</button>
    <button data-mode="style" aria-pressed="false">화풍별 (한 벌 일관성)</button>
    <span class="sep"></span><span class="lab">크기</span>
    <button data-view="big" aria-pressed="true">크게</button>
    <button data-view="card" aria-pressed="false">카드 크기 132px</button>
    <button data-view="read" aria-pressed="false">읽힘 시험 98px 흑백</button>
    <span class="sep"></span><span class="lab">변형</span>
    <button data-var="1" aria-pressed="true">1</button>
    <button data-var="2" aria-pressed="false">2</button>
  </div>
  <div class="bar" id="pick" role="toolbar" aria-label="고르기"></div>
  <div id="main"></div>
  <footer>원본: docs/design/ai-lab/ (manifest.json에 모델 · 프롬프트 조건 · 날짜) · 만드는 법: tools/art/stylelab/ · 실패 {len(fails)}건</footer>
</div>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-labelledby="lbt">
  <div class="t"><span id="lbt"></span><button id="lbc">닫기</button></div>
  <img id="lbi" alt="">
  <div class="nav"><button id="lbp">← 이전</button><button id="lbn">다음 →</button></div>
</div>
<script>
const D = {json.dumps(data, ensure_ascii=False)};
const S = {{ mode: 'target', v: 1, pick: null }};
const sName = Object.fromEntries(D.styles.map(s => [s.id, s.name]));
const tName = Object.fromEntries(D.targets.map(t => [t.id, t.name]));
const roleName = r => r === 'pro' ? 'Pro 모델' : 'Flash 모델';
const find = (t, s, r) => D.items.find(x => x.t === t && x.s === s && x.r === r && x.v === S.v) || D.items.find(x => x.t === t && x.s === s && x.r === r);
let shown = [];
function cell(src, cap, input) {{
  if (!src) return `<div class="cell miss">${{cap}} — 없음</div>`;
  const i = shown.push({{ src, cap }}) - 1;
  return `<div class="cell${{input ? ' input' : ''}}"><button class="img" data-i="${{i}}" aria-label="${{cap}} 크게 보기"><img src="${{src}}" alt="${{cap}}" loading="lazy"></button><span class="cap">${{cap}}</span></div>`;
}}
function render() {{
  shown = [];
  const pick = document.getElementById('pick');
  const list = S.mode === 'target' ? D.targets.map(t => [t.id, t.name]) : D.styles.map(s => [s.id, s.name]);
  if (!S.pick || !list.some(([id]) => id === S.pick)) S.pick = list[0][0];
  pick.innerHTML = '<span class="lab">' + (S.mode === 'target' ? '대상' : '화풍') + '</span>' + list.map(([id, n]) => `<button data-pick="${{id}}" aria-pressed="${{id === S.pick}}">${{n}}</button>`).join('');
  let html = '';
  if (S.mode === 'target') {{
    const t = D.targets.find(x => x.id === S.pick);
    html += `<section class="t"><h2>${{t.name}} <small>입력 스케치와 화풍 × 모델</small></h2><div class="grid">${{cell(t.input, '입력 스케치', true)}}</div></section>`;
    for (const s of D.styles) {{
      html += `<section class="t"><h2>${{s.name}}</h2><div class="grid">` + D.roles.map(r => {{ const x = find(t.id, s.id, r); return cell(x && x.f, `${{s.name}} · ${{roleName(r)}}`); }}).join('') + '</div></section>';
    }}
  }} else {{
    const s = D.styles.find(x => x.id === S.pick);
    for (const r of D.roles) {{
      html += `<section class="t"><h2>${{s.name}} <small>${{roleName(r)}} · 대상 ${{D.targets.length}}개 — 한 벌로 어울리는지</small></h2><div class="grid">` + D.targets.map(t => {{ const x = find(t.id, s.id, r); return cell(x && x.f, t.name); }}).join('') + '</div></section>';
    }}
  }}
  document.getElementById('main').innerHTML = html;
  document.querySelectorAll('button.img').forEach(b => b.onclick = () => open(+b.dataset.i));
  document.querySelectorAll('[data-pick]').forEach(b => b.onclick = () => {{ S.pick = b.dataset.pick; render(); }});
}}
const lb = document.getElementById('lb'), lbi = document.getElementById('lbi'), lbt = document.getElementById('lbt');
let cur = 0;
function open(i) {{ cur = (i + shown.length) % shown.length; lbi.src = shown[cur].src; lbi.alt = shown[cur].cap; lbt.textContent = shown[cur].cap; lb.hidden = false; document.getElementById('lbc').focus(); }}
document.getElementById('lbc').onclick = () => lb.hidden = true;
document.getElementById('lbp').onclick = () => open(cur - 1);
document.getElementById('lbn').onclick = () => open(cur + 1);
document.addEventListener('keydown', e => {{ if (lb.hidden) return; if (e.key === 'Escape') lb.hidden = true; if (e.key === 'ArrowLeft') open(cur - 1); if (e.key === 'ArrowRight') open(cur + 1); }});
document.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => {{ S.mode = b.dataset.mode; S.pick = null; document.querySelectorAll('[data-mode]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); render(); }});
document.querySelectorAll('[data-view]').forEach(b => b.onclick = () => {{ document.body.dataset.view = b.dataset.view; document.querySelectorAll('[data-view]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); }});
document.querySelectorAll('[data-var]').forEach(b => b.onclick = () => {{ S.v = +b.dataset.var; document.querySelectorAll('[data-var]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); render(); }});
document.body.dataset.view = 'big';
render();
</script>
"""
open(os.path.join(OUT, 'gallery.html'), 'w', encoding='utf-8').write(html)
print(f'gallery.html — 그림 {len(items)}장, 실패 {len(fails)}건')
