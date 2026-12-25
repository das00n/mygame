"""화면 시안 — 화풍 기준 그림 + 지금 화면 캡처를 Nano Banana 3에 넣어 화면 목업을 뽑는다(내부 검토용 AI 시안).

키 · 호출 · 「AI 시안 · 출시 금지」 표시는 화풍 실험실(tools/art/stylelab/generate.py)과 같다.
지시문은 tools/art/screens/screens.json 에 있다 — 고칠 때는 그 파일만 고친다.

실행:
  python3 tools/art/screens/render.py --only combat        # 한 화면
  python3 tools/art/screens/render.py --only combat --v 2  # 같은 화면 두 번째 안
  python3 tools/art/screens/render.py                      # 전부(이미 있는 안은 건너뛴다)
  python3 tools/art/screens/render.py --spec tools/art/screens/heroes.json   # 영웅 디자인 시트
  --raw-dir <레포 밖 폴더>                                 # 표시 없는 원본 PNG도 남긴다

결과: docs/design/ai-lab/screens/<id>__v<n>.jpg(1920 폭, 아래 띠에 표시) + 같은 폴더 manifest.json(모델 · 지시문 · 설정 · 날짜)
"""
import argparse
import base64
import io
import json
import mimetypes
import os
import sys
from datetime import datetime, timezone

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'stylelab'))
from generate import FONT, MARK, ROOT, call  # noqa: E402 — 같은 호출 · 표시 규칙을 쓴다

HERE = os.path.dirname(__file__)
_spec = sys.argv[sys.argv.index('--spec') + 1] if '--spec' in sys.argv else os.path.join(HERE, 'screens.json')
SPEC = json.load(open(_spec, encoding='utf-8'))
OUT = os.path.join(ROOT, SPEC.get('out', 'docs/design/ai-lab/screens'))
MANIFEST = os.path.join(OUT, 'manifest.json')


def part(rel):
    mime = mimetypes.guess_type(rel)[0] or 'image/png'
    data = open(os.path.join(ROOT, rel), 'rb').read()
    if '__v' in rel:  # 우리가 뽑은 시안 — finish()가 붙인 아래 표시 띠를 떼고 넣는다
        im = Image.open(io.BytesIO(data))
        buf = io.BytesIO()
        im.crop((0, 0, im.width, im.height - 44)).save(buf, 'JPEG', quality=92)
        data = buf.getvalue()
    return {'inline_data': {'mime_type': mime, 'data': base64.b64encode(data).decode()}}


def finish(raw):
    im = Image.open(io.BytesIO(raw)).convert('RGB')
    if im.width > 1920:
        im = im.resize((1920, round(im.height * 1920 / im.width)), Image.LANCZOS)
    # 표시는 화면 밖 아래 띠에 — 화면 구석의 버튼(턴 종료 등)을 가리지 않게
    out = Image.new('RGB', (im.width, im.height + 44), (20, 16, 12))
    out.paste(im, (0, 0))
    d = ImageDraw.Draw(out)
    f = ImageFont.truetype(FONT, 24)
    d.text((out.width - d.textlength(MARK, font=f) - 24, im.height + 8), MARK, font=f, fill=(255, 236, 200))
    buf = io.BytesIO()
    out.save(buf, 'JPEG', quality=86)
    return buf.getvalue(), out.size


def render(s, v, size, raw_dir=None):
    path = os.path.join(OUT, f"{s['id']}__v{v}.jpg")
    if os.path.exists(path):
        return 'skip'
    text = '\n\n'.join(x for x in (SPEC['common'], SPEC.get('sheet'), s['prompt'], SPEC['avoid']) if x)
    refs = s.get('layout') or []
    inputs = [SPEC['anchor']['path']] + ([refs] if isinstance(refs, str) else refs)
    parts = [part(x) for x in inputs] + [{'text': text}]
    cfg = {'responseModalities': ['TEXT', 'IMAGE'], 'imageConfig': {'aspectRatio': '16:9', **({'imageSize': size} if size else {})}}
    entry = {'file': os.path.basename(path), 'screen': s['id'], 'title': s['title'], 'variant': v, 'model': SPEC['model'],
             'inputs': inputs, 'prompt': text,
             'config': cfg, 'date': datetime.now(timezone.utc).isoformat(timespec='seconds')}
    try:
        r = call('POST', f"/models/{SPEC['model']}:generateContent", {'contents': [{'parts': parts}], 'generationConfig': cfg})
        out = ((r.get('candidates') or [{}])[0].get('content') or {}).get('parts') or []
        img = next((p for p in out if 'inlineData' in p or 'inline_data' in p), None)
        if not img:
            entry.update(ok=False, reason=str((r.get('candidates') or [{}])[0].get('finishReason') or r.get('promptFeedback') or 'no image')[:300])
        else:
            raw = base64.b64decode((img.get('inlineData') or img.get('inline_data'))['data'])
            if raw_dir:  # 표시 없는 원본 — 레포 밖에 둔다(크다)
                os.makedirs(raw_dir, exist_ok=True)
                open(os.path.join(raw_dir, f"{s['id']}__v{v}.png"), 'wb').write(raw)
            jpg, wh = finish(raw)
            os.makedirs(OUT, exist_ok=True)
            open(path, 'wb').write(jpg)
            entry.update(ok=True, rawSize=list(Image.open(io.BytesIO(raw)).size), savedSize=list(wh),
                         usage=r.get('usageMetadata'))
    except Exception as e:
        entry.update(ok=False, reason=str(e)[:300])
    m = json.load(open(MANIFEST, encoding='utf-8')) if os.path.exists(MANIFEST) else {'about': SPEC['about'], 'anchor': SPEC['anchor'], 'items': []}
    m['items'] = [x for x in m['items'] if x['file'] != entry['file']] + [entry]
    os.makedirs(OUT, exist_ok=True)
    json.dump(m, open(MANIFEST, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return 'ok' if entry['ok'] else 'fail: ' + entry['reason']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', help='화면 id 쉼표 목록')
    ap.add_argument('--v', type=int, default=1, help='안 번호')
    ap.add_argument('--size', default='2K', help="imageSize(1K · 2K · 4K), 빈 값이면 넣지 않는다")
    ap.add_argument('--raw-dir', help='표시 없는 원본 PNG를 둘 폴더(레포 밖)')
    ap.add_argument('--spec', help='지시문 파일(기본 screens.json, 예: heroes.json)')
    a = ap.parse_args()
    for s in SPEC.get('items') or SPEC['screens']:
        if a.only and s['id'] not in a.only.split(','):
            continue
        print(f"{s['id']:8} v{a.v}  {render(s, a.v, a.size, a.raw_dir)}", flush=True)


if __name__ == '__main__':
    main()
