"""동시대 작품 · 캐릭터 레퍼런스의 참고 그림 받기 — 저작권이 있는 홍보 화면 · 스틸이라 레포 밖 폴더에만 둔다.

실행: python3 -I tools/art/refs/fetch_contemporary.py <레포 밖 빈 폴더>
  → <폴더>/<작품 id>-<n>.jpg (긴 변 1280px). 이미 있는 파일은 건너뛴다.
입력: docs/research/style-refs/contemporary-images.json · characters.json (주소 · 권리자 · 출처)
그다음: python3 -I tools/art/refs/board.py <출력 폴더> <이 폴더>
"""
import io
import json
import os
import ssl
import sys
import time
import urllib.request

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) reference-board'}
CTX = ssl.create_default_context(cafile=os.environ.get('SSL_CERT_FILE') or (os.path.exists('/root/.ccr/ca-bundle.crt') and '/root/.ccr/ca-bundle.crt') or None)


def get(url, referer):
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers=dict(UA, Referer=referer))
            return urllib.request.urlopen(req, timeout=40, context=CTX).read()
        except Exception as e:  # 받은 파일 서버가 가끔 끊는다
            err = e
            time.sleep(2 + 3 * i)
    raise err


def main():
    out = os.path.abspath(sys.argv[1])
    if out.startswith(ROOT + os.sep):
        sys.exit('레포 안에는 받지 않는다. 레포 밖 폴더를 준다.')
    os.makedirs(out, exist_ok=True)
    refs = os.path.join(ROOT, 'docs/research/style-refs')
    items = json.load(open(os.path.join(refs, 'contemporary-images.json'), encoding='utf-8'))['items']
    for c in json.load(open(os.path.join(refs, 'characters.json'), encoding='utf-8'))['items']:
        items += [dict(im, work=c['id']) for im in c['images']]
    bad = 0
    for it in items:
        name = f'{it["work"]}-{it["n"]}.jpg'
        p = os.path.join(out, name)
        if os.path.exists(p):
            continue
        try:
            im = Image.open(io.BytesIO(get(it['url'], it['page']))).convert('RGB')
        except Exception as e:
            bad += 1
            print(name, '실패', e)
            continue
        if it.get('crop'):
            x0, y0, x1, y1 = it['crop']
            im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
        im.thumbnail((1280, 1280), Image.LANCZOS)
        im.save(p, 'JPEG', quality=84, optimize=True)
        print(name, im.size)
    print(f'{len(items) - bad}/{len(items)}장 → {out}')


if __name__ == '__main__':
    main()
