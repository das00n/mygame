"""단계 0 화풍 실험실 — Gemini 이미지 모델로 입력 스케치를 화풍별로 렌더한다(내부 검토용 AI 시안).

키: 환경의 네트워크 비밀(호스트 generativelanguage.googleapis.com,
헤더 x-goog-api-key)이 프록시에서 요청에 붙는다. 대안으로 환경 변수 GEMINI_API_KEY 가 있으면 그 값을 헤더로 보낸다.

실행 (먼저 node --import tsx tools/art/stylelab/prepare.mjs 로 입력 스케치를 만든다):
  python3 tools/art/stylelab/generate.py --models          # 쓸 수 있는 이미지 모델과 고를 모델만 본다(생성 없음)
  python3 tools/art/stylelab/generate.py --dry             # 만들 장수만 센다
  python3 tools/art/stylelab/generate.py --only c-medium --variants 1   # 시험 한 묶음
  python3 tools/art/stylelab/generate.py                   # 전부(이미 있는 것은 건너뛴다)

결과: docs/design/ai-lab/<화풍>/<대상>__<모델역할>__v<n>.jpg + docs/design/ai-lab/manifest.json
모든 그림 오른쪽 아래에 「AI 시안 · 출시 금지」를 박는다. 게임 빌드·상점 자료에 쓰지 않는다(tests/ai-lab.test.ts).
"""
import argparse
import base64
import io
import json
import os
import ssl
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
LAB = json.load(open(os.path.join(ROOT, 'tools/art/stylelab/lab.json'), encoding='utf-8'))
CARDS = {c['id']: c for c in json.load(open(os.path.join(ROOT, 'data/art/cards.json'), encoding='utf-8'))['cards']}
OUT = os.path.join(ROOT, 'docs/design/ai-lab')
INPUT = os.path.join(OUT, '_input')
MANIFEST = os.path.join(OUT, 'manifest.json')
API = 'https://generativelanguage.googleapis.com/v1beta'
FONT = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
MARK = 'AI 시안 · 출시 금지'
# 장당 예상 비용(USD) — docs/14-graphics-pipeline-research.md 의 공식 가격 인용값. 실제 청구는 Google 콘솔에서 본다.
COST = {'flash': 0.039, 'pro': 0.134}

ctx = ssl.create_default_context(cafile=os.environ.get('SSL_CERT_FILE') or '/root/.ccr/ca-bundle.crt')
lock = threading.Lock()


def call(method, path, body=None, tries=5):
    data = json.dumps(body).encode() if body is not None else None
    for i in range(tries):
        headers = {'Content-Type': 'application/json'}
        if os.environ.get('GEMINI_API_KEY'):  # 대안 경로: 네트워크 비밀 대신 환경 변수로 넣은 경우
            headers['x-goog-api-key'] = os.environ['GEMINI_API_KEY']
        req = urllib.request.Request(API + path, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, context=ctx, timeout=180) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors='replace')[:400]
            if e.code in (429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(2 ** (i + 1))
                continue
            raise RuntimeError(f'HTTP {e.code}: {msg}')
        except (urllib.error.URLError, TimeoutError) as e:
            if i < tries - 1:
                time.sleep(2 ** (i + 1))
                continue
            raise RuntimeError(f'연결 실패: {e}')


def pick_models():
    names = []
    tok = ''
    while True:
        r = call('GET', f'/models?pageSize=1000{"&pageToken=" + tok if tok else ""}')
        for m in r.get('models', []):
            if 'generateContent' in m.get('supportedGenerationMethods', []) and 'image' in m['name']:
                names.append(m['name'].split('/', 1)[1])
        tok = r.get('nextPageToken')
        if not tok:
            break
    chosen = {}
    for spec in LAB['models']:
        for pref in spec['prefer']:
            cands = sorted([n for n in names if n.startswith(pref)], key=lambda n: ('preview' in n, len(n)))
            if cands:
                chosen[spec['role']] = cands[0]
                break
    return names, chosen


def brief_text(t):
    if 'card' in t:
        b = CARDS[t['card']]
        lines = [
            f"주제: {b['subject']}",
            f"순간: {b['action']}",
            f"구도: {b['composition']}",
            f"복식: {' / '.join(b.get('costume') or [])}",
            f"무구: {' / '.join(b.get('propsText') or [])}",
            f"모티프: {b.get('motif', '')}",
            f"분위기: {b.get('mood', '')}",
        ]
        avoid = b.get('avoid', '')
    else:
        b = t['brief']
        lines = [f"주제: {b['subject']}", f"순간: {b['action']}", f"구도: {b['composition']}", f"복식: {b['costume']}", f"무구: {b['props']}", f"분위기: {b['mood']}"]
        avoid = ''
    return '\n'.join(lines), avoid


def prompt_for(t, style):
    scene, avoid = brief_text(t)
    return (
        f"{LAB['common']}\n\nSTYLE: {style['prompt']}\n\nSCENE (Korean brief — follow it):\n{scene}\n\n"
        f"AVOID: {LAB['avoid']} {avoid}".strip()
    )


def finish(raw, aspect):
    im = Image.open(io.BytesIO(raw)).convert('RGB')
    if aspect == '16:9':  # 카드는 16:10 — 좌우를 조금 자른다
        tw = round(im.height * 16 / 10)
        if tw < im.width:
            x = (im.width - tw) // 2
            im = im.crop((x, 0, x + tw, im.height))
        im = im.resize((1024, 640), Image.LANCZOS)
    else:
        im.thumbnail((1024, 1024), Image.LANCZOS)
    d = ImageDraw.Draw(im, 'RGBA')
    f = ImageFont.truetype(FONT, 22)
    w = d.textlength(MARK, font=f)
    x, y = im.width - w - 22, im.height - 40
    d.rectangle((x - 10, y - 6, x + w + 10, y + 30), fill=(20, 16, 12, 170))
    d.text((x, y), MARK, font=f, fill=(255, 236, 200, 235))
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=84)
    return buf.getvalue()


def job_path(style, t, role, v):
    return os.path.join(OUT, style['id'], f"{t['id']}__{role}__v{v}.jpg")


def run_one(model, role, style, t, v, manifest):
    path = job_path(style, t, role, v)
    if os.path.exists(path):
        return 'skip'
    sketch = base64.b64encode(open(os.path.join(INPUT, f"{t['id']}.png"), 'rb').read()).decode()
    prompt = prompt_for(t, style)
    body = {
        'contents': [{'parts': [{'inline_data': {'mime_type': 'image/png', 'data': sketch}}, {'text': prompt}]}],
        'generationConfig': {'responseModalities': ['TEXT', 'IMAGE'], 'imageConfig': {'aspectRatio': t['aspect']}},
    }
    entry = {'file': os.path.relpath(path, OUT), 'target': t['id'], 'card': t.get('card'), 'style': style['id'], 'model': model, 'role': role,
             'variant': v, 'date': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'estUsd': COST.get(role)}
    try:
        r = call('POST', f'/models/{model}:generateContent', body)
        parts = ((r.get('candidates') or [{}])[0].get('content') or {}).get('parts') or []
        img = next((p for p in parts if 'inlineData' in p or 'inline_data' in p), None)
        if not img:
            reason = (r.get('candidates') or [{}])[0].get('finishReason') or r.get('promptFeedback') or 'no image'
            entry.update(ok=False, reason=str(reason)[:300])
        else:
            data = (img.get('inlineData') or img.get('inline_data'))['data']
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, 'wb').write(finish(base64.b64decode(data), t['aspect']))
            entry.update(ok=True)
    except Exception as e:
        entry.update(ok=False, reason=str(e)[:300])
    with lock:
        manifest['items'] = [x for x in manifest['items'] if x['file'] != entry['file']] + [entry]
        json.dump(manifest, open(MANIFEST, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return 'ok' if entry.get('ok') else 'fail: ' + entry.get('reason', '')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--models', action='store_true')
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--only', help='대상 id 쉼표 목록')
    ap.add_argument('--styles', help='화풍 id 쉼표 목록')
    ap.add_argument('--roles', help='flash,pro')
    ap.add_argument('--variants', type=int, default=LAB['variants'])
    ap.add_argument('--workers', type=int, default=3)
    a = ap.parse_args()

    targets = [t for t in LAB['targets'] if not a.only or t['id'] in a.only.split(',')]
    styles = [s for s in LAB['styles'] if not a.styles or s['id'] in a.styles.split(',')]
    roles = [m['role'] for m in LAB['models'] if not a.roles or m['role'] in a.roles.split(',')]
    n = len(targets) * len(styles) * len(roles) * a.variants
    if a.dry:
        print(f'{len(targets)} 대상 × {len(styles)} 화풍 × {len(roles)} 모델 × {a.variants} = {n}장, 예상 ${sum(COST[r] for r in roles) * len(targets) * len(styles) * a.variants:.2f}')
        return
    names, chosen = pick_models()
    print('이미지 모델:', ', '.join(names) or '(없음)')
    print('고른 모델:', chosen)
    if a.models:
        return
    missing = [r for r in roles if r not in chosen]
    if missing:
        sys.exit(f'모델을 못 골랐다: {missing} — lab.json models.prefer 를 위 목록에 맞게 고칠 것')
    manifest = json.load(open(MANIFEST, encoding='utf-8')) if os.path.exists(MANIFEST) else {'about': LAB['about'], 'items': []}
    jobs = [(chosen[r], r, s, t, v) for t in targets for s in styles for r in roles for v in range(1, a.variants + 1)]
    done = {'ok': 0, 'skip': 0, 'fail': 0}
    with ThreadPoolExecutor(a.workers) as ex:
        for (model, role, s, t, v), res in zip(jobs, ex.map(lambda j: run_one(*j, manifest), jobs)):
            k = 'ok' if res == 'ok' else 'skip' if res == 'skip' else 'fail'
            done[k] += 1
            print(f"{t['id']:16} {s['id']:9} {role:5} v{v}  {res}", flush=True)
    print('끝:', done, f"· 이번 실행 예상 비용 ${sum(COST[r] for (_, r, *_rest) in jobs) * done['ok'] / max(1, len(jobs)):.2f}(대략)")


if __name__ == '__main__':
    main()
