"""전통 미술 레퍼런스 내려받기 — docs/research/style-refs/traditional.json 의 자유 라이선스 항목만.

받기 직전에 소장 기관에서 라이선스를 다시 확인한다(Met API isPublicDomain · Cleveland API CC0 ·
LACMA 페이지 publicDomain:1 · e뮤지엄 페이지 '제 1유형' · Commons API 라이선스 틀). 확인이 안 되면 받지 않는다.

실행:
  python3 -I tools/art/refs/fetch.py --raw <빈 임시 폴더>            # status=ok 항목
  python3 -I tools/art/refs/fetch.py --raw <폴더> --also-uncertain   # 그림을 못 본 공공누리 1유형 항목도 시도
  python3 -I tools/art/refs/fetch.py --raw <폴더> --only MSD-01,UW-02
  python3 -I tools/art/refs/fetch.py --raw <폴더> --local <브라우저로 받은 폴더> --only UW-02,UW-03

결과: docs/design/references/traditional/<id>.jpg (긴 변 1600px 이하로 줄인 사본) + docs/design/references/sources.json
원본은 --raw 폴더에만 둔다(저장소에 넣지 않는다). 게임 빌드에는 쓰지 않는 참고 자료다.
"""
import argparse
import http.cookiejar
import io
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(ROOT, 'docs/research/style-refs/traditional.json')
OUT = os.path.join(ROOT, 'docs/design/references/traditional')
BOOK = os.path.join(ROOT, 'docs/design/references/sources.json')
UA = 'Mozilla/5.0 (X11; Linux x86_64) reference-board-fetch/1.0'
OPEN = ('CC0', 'Public Domain', 'CC BY 4.0', 'KOGL Type 1')

ctx = ssl.create_default_context(cafile=os.environ.get('SSL_CERT_FILE') or '/root/.ccr/ca-bundle.crt')
jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx), urllib.request.HTTPCookieProcessor(jar))
Image.MAX_IMAGE_PIXELS = 400_000_000


def get(url, tries=4, referer=None):
    for i in range(tries):
        headers = {'User-Agent': UA}
        if referer:
            headers['Referer'] = referer
        try:
            with opener.open(urllib.request.Request(url, headers=headers), timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504, 522) and i < tries - 1:
                time.sleep(3 * (i + 1))
                continue
            raise RuntimeError(f'HTTP {e.code}')
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if i < tries - 1:
                time.sleep(3 * (i + 1))
                continue
            raise RuntimeError(f'연결 실패: {e}')


def resolve(it):
    """(이미지 URL 목록, 라이선스 확인 근거) — 확인 실패면 예외."""
    page = it['item_page_url']
    host = urllib.parse.urlparse(page).netloc
    if 'metmuseum.org' in host:
        d = json.loads(get(it.get('api_url') or 'https://collectionapi.metmuseum.org/public/collection/v1/objects/' + page.rstrip('/').rsplit('/', 1)[1]))
        if d.get('isPublicDomain') is not True:
            raise RuntimeError('Met isPublicDomain 아님')
        return [d['primaryImage'] or it['image_url']], 'Met Collection API isPublicDomain=true'
    if 'clevelandart.org' in host:
        d = json.loads(get('https://openaccess-api.clevelandart.org/api/artworks/' + page.rstrip('/').rsplit('/', 1)[1]))['data']
        if d.get('share_license_status') != 'CC0':
            raise RuntimeError('Cleveland CC0 아님')
        im = d.get('images') or {}
        return [im[k]['url'] for k in ('print', 'web') if im.get(k)], 'Cleveland Open Access API share_license_status=CC0'
    if 'lacma.org' in host:
        html = get(page).decode('utf-8', 'replace')
        if 'publicDomain\\":1' not in html and '"publicDomain":1' not in html:
            raise RuntimeError('LACMA publicDomain:1 없음')
        return [it['image_url']], 'LACMA 작품 페이지 publicDomain:1'
    if 'emuseum.go.kr' in host:
        if not jar:
            get('https://www.emuseum.go.kr/main')
        html = get(page).decode('utf-8', 'replace')
        if not re.search(r'제\s*1\s*유형', html):
            raise RuntimeError("e뮤지엄 '제 1유형' 표시 없음")
        urls = []
        for src in re.findall(r'<img src="(/IMG/[^"]+)" alt="[^"]*번째 이미지"', html):
            u = 'https://www.emuseum.go.kr' + src
            if u not in urls:
                urls.append(u)
        if not urls:
            raise RuntimeError('e뮤지엄 이미지 주소 없음')
        return urls, "e뮤지엄 작품 페이지 '제 1유형 : 출처표시'"
    if 'wikimedia.org' in host:
        title = urllib.parse.unquote(page.split('/wiki/', 1)[1])
        q = urllib.parse.urlencode({'action': 'query', 'titles': title, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata', 'iiurlwidth': 1280, 'format': 'json'})
        pages = json.loads(get('https://commons.wikimedia.org/w/api.php?' + q))['query']['pages']
        info = next(iter(pages.values()))['imageinfo'][0]
        lic = info['extmetadata'].get('LicenseShortName', {}).get('value', '')
        if lic not in ('CC0', 'Public domain', 'CC BY 4.0', 'KOGL Type 1'):
            raise RuntimeError(f'Commons 라이선스 {lic!r}')
        return [info.get('thumburl') or info['url']], f'Commons API LicenseShortName={lic}'
    raise RuntimeError('모르는 출처')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--raw', required=True, help='원본을 둘 빈 임시 폴더(저장소 밖)')
    ap.add_argument('--only')
    ap.add_argument('--also-uncertain', action='store_true')
    ap.add_argument('--local', help='이미 받아 둔 원본 폴더(<id>.jpg) — e뮤지엄 이미지 서버가 500일 때 브라우저로 받은 것. 라이선스 확인은 그대로 한다')
    a = ap.parse_args()
    os.makedirs(a.raw, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    items = json.load(open(SRC, encoding='utf-8'))['items']
    book = json.load(open(BOOK, encoding='utf-8')) if os.path.exists(BOOK) else {
        'about': '전통 미술 레퍼런스 사본의 출처 장부. 자유 라이선스(CC0 · 퍼블릭 도메인 · CC BY · 공공누리 제1유형)만 둔다. 화풍 참고용이며 게임 빌드에는 쓰지 않는다. 목록·선정 이유는 docs/research/style-refs/traditional.md.',
        'files': [],
    }
    have = {f['id']: f for f in book['files']}
    want = [it for it in items if it['license'] in OPEN and (it['status'] == 'ok' or (a.also_uncertain and it['status'] == 'uncertain'))]
    if a.only:
        want = [it for it in items if it['id'] in a.only.split(',')]
    for it in want:
        out = os.path.join(OUT, it['id'] + '.jpg')
        if it['id'] in have and os.path.exists(out):
            print(it['id'], 'skip')
            continue
        try:
            urls, basis = resolve(it)
            raw = None
            local = os.path.join(a.local, it['id'] + '.jpg') if a.local else ''
            if local and os.path.exists(local) and os.path.getsize(local) > 20000:
                raw = open(local, 'rb').read()
                im = Image.open(io.BytesIO(raw))
                im.load()
                urls = []
            for u in urls:
                try:
                    raw = get(u, referer=it['item_page_url'])
                    im = Image.open(io.BytesIO(raw))
                    im.load()
                    break
                except Exception as e:  # 다음 후보(작은 판)로
                    raw, err = None, e
            if raw is None:
                raise RuntimeError(f'이미지 받기 실패: {err}')
            open(os.path.join(a.raw, it['id'] + '.jpg'), 'wb').write(raw)
            w0, h0 = im.size
            im = im.convert('RGB')
            if it.get('crop'):  # 액자·매트째 찍힌 사진 — 그림 부분만(비율 좌표)
                x0, y0, x1, y1 = it['crop']
                im = im.crop((round(x0 * w0), round(y0 * h0), round(x1 * w0), round(y1 * h0)))
            cap = 2400 if max(im.size) / min(im.size) > 2.2 else 1600
            im.thumbnail((cap, cap), Image.LANCZOS)
            im.save(out, 'JPEG', quality=84, optimize=True)
            have[it['id']] = {
                'id': it['id'], 'path': os.path.relpath(out, ROOT), 'title': it['title_ko'], 'title_en': it['title_en'], 'holder': it['holder'],
                'license': it['license'], 'license_terms': it['license_terms_url'], 'verified': f'{date.today().isoformat()} · {basis}',
                'source': it['item_page_url'], 'attribution': it['attribution'], 'original_px': [w0, h0], 'copy_px': list(im.size),
            }
            if it.get('crop'):
                have[it['id']]['crop'] = it['crop']
            print(it['id'], 'ok', f'{w0}x{h0} → {im.size[0]}x{im.size[1]}', flush=True)
        except Exception as e:
            print(it['id'], 'FAIL', e, flush=True)
        book['files'] = [have[k] for k in sorted(have)]
        json.dump(book, open(BOOK, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(0.4)


if __name__ == '__main__':
    main()
