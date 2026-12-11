"""레퍼런스 보드 만들기 — 전통 원전(그림) + 동시대 작품(그림 2장 + 링크) + 캐릭터 레퍼런스 + 화풍 묶음을 한 페이지로.

실행: python3 -I tools/art/refs/board.py <출력 폴더> [동시대 그림 폴더] [--picks docs/design/references/picks.json]
  → --picks 를 주면 고른 것의 그림만 보이는 페이지(picks.template.html)를 만든다
  → <폴더>/index.html · thumb/<id>.jpg(작은 판) · img/<id>.jpg(긴 변 1600px 사본)
  → 동시대 그림 폴더(fetch_contemporary.py 가 레포 밖에 받은 것)를 주면 cthumb/ · cimg/<작품>-<n>.jpg 도 만든다
입력: docs/research/style-refs/traditional.json · contemporary.md · contemporary-images.json · characters.json, docs/design/references/sources.json · bundles.json · traditional/
"""
import json
import os
import re
import shutil
import sys

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
REFS = os.path.join(ROOT, 'docs/design/references')
HOLDER = [('LACMA', 'LACMA'), ('Metropolitan', '메트로폴리탄'), ('Cleveland', '클리블랜드'), ('국립중앙박물관', '국립중앙박물관'), ('국립민속박물관', '국립민속박물관'), ('British Library', '영국도서관')]


def clean(s):
    return re.sub(r'\*\*|<br\s*/?>', '', s).strip()


def note(s):  # 조사 문서 안쪽을 가리키는 말은 보드에서 뺀다
    s = re.sub(r'\s*내려받기는 §[\d.]+\s*방법', '', s or '')
    s = re.sub(r'\s*\((?:11-card-art )?§[^)]*\)', '', s)
    return re.sub(r'\((?:ink|paper|minhwa)\)', '', s).strip()


def contemporary():
    s = open(os.path.join(ROOT, 'docs/research/style-refs/contemporary.md'), encoding='utf-8').read()
    meta = {}
    for line in s.split('### 0.1 방향 요약')[1].split('### 0.2')[0].split('\n'):
        c = [clean(x) for x in line.strip().strip('|').split(' | ')]
        if len(c) == 8 and re.fullmatch(r'[A-G]', c[0]):
            meta[c[0]] = dict(name=c[1], tone=c[3], read=c[4], small=c[5], risk=c[6], role=c[7])
    dirs = []
    for block in re.split(r'\n### ', s.split('\n## 1. 방향별 레퍼런스')[1].split('\n## 2. ')[0])[1:]:
        k = block[0]
        quote = next((l[2:] for l in block.split('\n') if l.startswith('> ')), '')
        ws = []
        for row in [l for l in block.split('\n') if l.startswith('| **')]:
            c = [x.strip() for x in row.strip().strip('|').split(' | ')]
            title = re.match(r'\*\*(.+?)\*\*', c[0]).group(1)
            links = [dict(label=a, url=b) for a, b in re.findall(r'\[([^\]]+)\]\((https://[^)\s]+)\)', c[0])]
            rest = re.sub(r'\[([^\]]+)\]\([^)]+\)', '', c[0][c[0].index('**', 2) + 2:])
            rest = re.sub(r'(\s*·\s*)+$', '', re.sub(r'(\s*·\s*){2,}', ' · ', rest)).strip(' —·')
            ws.append(dict(id=f'{k}{len(ws) + 1}', t=title, meta=clean(rest), links=links, look=clean(c[1]), borrow=clean(c[2]), avoid=clean(c[3]), use=clean(c[4]), fit=clean(c[5])))
        dirs.append(dict(k=k, quote=quote, works=ws, **meta[k]))
    return dirs


def main():
    args, pk = sys.argv[1:], None
    if '--picks' in args:
        i = args.index('--picks')
        pk = json.load(open(args[i + 1], encoding='utf-8'))
        del args[i:i + 2]
    out = args[0]
    store = args[1] if len(args) > 1 else None
    dirs = ('thumb', 'img') + (('cthumb', 'cimg') if store else ())
    for d in dirs:
        if d.startswith('c'):  # 목록에서 빠진 그림이 남지 않게
            shutil.rmtree(os.path.join(out, d), ignore_errors=True)
        os.makedirs(os.path.join(out, d), exist_ok=True)
    src = json.load(open(os.path.join(ROOT, 'docs/research/style-refs/traditional.json'), encoding='utf-8'))
    book = {f['id']: f for f in json.load(open(os.path.join(REFS, 'sources.json'), encoding='utf-8'))['files']}
    trad, cats = [], []
    for it in src['items']:
        if it['id'] not in book:
            continue
        p = os.path.join(ROOT, book[it['id']]['path'])
        im = Image.open(p).convert('RGB')
        shutil.copyfile(p, os.path.join(out, 'img', it['id'] + '.jpg'))
        im.thumbnail((480, 900), Image.LANCZOS)
        im.save(os.path.join(out, 'thumb', it['id'] + '.jpg'), 'JPEG', quality=76, optimize=True)
        if it['category'] not in cats:
            cats.append(it['category'])
        trad.append(dict(id=it['id'], t=it['title_ko'], en=it['title_en'], cat=it['category'], period=it['period'], medium=it.get('medium') or '',
                         holder=it['holder'], holderShort=next((v for k, v in HOLDER if k in it['holder']), it['holder']), lic=it['license'],
                         src=it['item_page_url'], attr=it['attribution'], desc=it.get('description') or '', notes=note(it.get('notes')),
                         use=it.get('use_for') or [], star=it.get('shortlist_rank'), why=note(it.get('shortlist_reason')), w=im.width, h=im.height))
    bundles = json.load(open(os.path.join(REFS, 'bundles.json'), encoding='utf-8'))['bundles']
    refs = os.path.join(ROOT, 'docs/research/style-refs')
    cj = json.load(open(os.path.join(refs, 'characters.json'), encoding='utf-8'))
    chars = [dict(id=c['id'], medium=c['medium'], t=c['title'], en=c.get('title_en') or '', meta=c['meta'], credit=c['credit'], links=c['links'], who=c['characters'],
                  look=c['look'], borrow=c['borrow'], avoid=c['avoid'], roles=c['roles'], fit=c['fit'], why=c['fit_reason']) for c in cj['items']]
    data = dict(trad=trad, cats=cats, dirs=contemporary(), bundles=bundles, chars=chars, roles=cj['roles'], style=cj['style'])
    shots = 0
    if store:  # 저작권이 있는 화면 · 스틸: 레포 밖 폴더에서만 읽는다
        works = {w['id']: w for d in data['dirs'] for w in d['works']}
        works.update({c['id']: c for c in chars})
        pics = json.load(open(os.path.join(refs, 'contemporary-images.json'), encoding='utf-8'))['items']
        pics += [dict(im, work=c['id'], credit=c['credit']) for c in cj['items'] for im in c['images']]
        for it in pics:
            name = f'{it["work"]}-{it["n"]}'
            p = os.path.join(store, name + '.jpg')
            if not os.path.exists(p):
                continue
            shutil.copyfile(p, os.path.join(out, 'cimg', name + '.jpg'))
            im = Image.open(p).convert('RGB')
            im.thumbnail((600, 600), Image.LANCZOS)
            im.save(os.path.join(out, 'cthumb', name + '.jpg'), 'JPEG', quality=76, optimize=True)
            works[it['work']].setdefault('shots', []).append(dict(id=name, what=it['what'], credit=it['credit'], source=it['source'], page=it['page'], tall=im.height > im.width * 1.1, w=im.width, h=im.height))
            shots += 1
    name = 'board.template.html'
    if pk:  # 고른 것만: 그림과 작품 이름만 남긴다
        byid = {w['id']: w for d in data['dirs'] for w in d['works']}
        byid.update({c['id']: c for c in chars})
        def entry(i):
            if i in byid and byid[i].get('shots'):
                return dict(id=i, t=byid[i]['t'], pics=[dict(src=f'cimg/{s["id"]}.jpg', w=s['w'], h=s['h'], what=s['what'], credit=s['credit'], source=s['source'], page=s['page']) for s in byid[i]['shots']])
            x = next((t for t in trad if t['id'] == i), None)
            if x:
                return dict(id=i, t=x['t'], pics=[dict(src=f'img/{i}.jpg', w=x['w'], h=x['h'], what=x['desc'], credit=x['attr'], source=x['holderShort'], page=x['src'])])
        groups = pk.get('groups') or [dict(name='고른 것', ids=pk['ids'], per=2)]
        def only(g, e):  # 묶음이 고른 그림만 (번호는 작품 안 순번)
            keep = (g.get('only') or {}).get(e['id'])
            if keep:
                by_n = {int(p['src'].rsplit('-', 1)[1][:-4]): p for p in e['pics']}
                e = dict(e, pics=[by_n[n] for n in keep if n in by_n])
            return e
        groups = [dict(g, items=[only(g, e) for e in map(entry, g['ids']) if e]) for g in groups]
        data, name = dict(picked=pk['picked'], decided=pk.get('decided'), decision=pk.get('decision'), groups=groups), 'picks.template.html'
        n = [it for g in groups for it in g['items']]
        print(f'고른 것 {len(n)}/{len(pk["ids"])}건 · 묶음 {len(groups)}개 · 그림 {sum(len(i["pics"]) for i in n)}장')
    tpl = open(os.path.join(os.path.dirname(__file__), name), encoding='utf-8').read()
    html = tpl.replace('/*__DATA__*/', json.dumps(data, ensure_ascii=False).replace('<', '\\u003c'))
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(html)
    files = {f'{d}/{n}': os.path.join(out, d, n) for d in dirs for n in sorted(os.listdir(os.path.join(out, d)))}
    json.dump(files, open(os.path.join(out, 'files.json'), 'w'), indent=0)
    size = sum(os.path.getsize(v) for v in files.values())
    if not pk:
        print(f'전통 {len(trad)}점 · 동시대 {sum(len(d["works"]) for d in data["dirs"])}편 · 캐릭터 {len(chars)}건(그림 모두 {shots}장) · 묶음 {len(bundles)}개 · 파일 {len(files)}개 {size / 1e6:.1f}MB · index.html {len(html.encode()) / 1e3:.0f}KB')


if __name__ == '__main__':
    main()
