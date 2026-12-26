"""움직임 시연 재료 — 초록 배경 시안을 투명 그림과 「바깥 먹선 거리 지도」로 바꾼다(내부 검토용 AI 시안).

거리 지도: 인물 바깥 점마다 윤곽에서 떨어진 거리(0~40px, 1600×900 기준)를 붓의 누름으로 나눈 값.
화면에서 이 값이 굵기보다 작은 곳을 먹으로 칠하면 바깥선 굵기를 그 자리에서 바꿀 수 있다.

실행: python3 tools/art/motion/prep.py <표시 없는 원본 PNG 폴더>   (numpy · scipy · Pillow)
결과: docs/design/ai-lab/ink/cut/
"""
import os
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

ROOT = os.path.join(os.path.dirname(__file__), '..', '..', '..')
OUT = os.path.join(ROOT, 'docs/design/ai-lab/ink/cut')
FACE = (1150, 165, 85, 95)  # 1920×1080 기준 — 얼굴은 안쪽 선을 굵히지 않는다
JOBS = {'posu-stance': FACE, 'posu-dash': FACE, 'posu-shoot': FACE, 'nakseon': (800, 190, 100, 90)}
W, H = 1600, 900


def noise(shape, sigma, seed):
    n = nd.gaussian_filter(np.random.default_rng(seed).standard_normal(shape), sigma)
    return n / n.std()


def cut(raw, face):
    im = Image.open(raw).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    # 안쪽 먹선 굵히기: 검은 곳만 번지게 하고 얼굴은 뺀다
    # 자리마다 0 · 2 · 4px 로 달리 번지게 해 붓의 누름을 흉내 낸다
    press = noise(a.shape[:2], 34, 5)[..., None]
    thin, thick = (np.asarray(im.filter(ImageFilter.MinFilter(k))).astype(np.float32) for k in (5, 9))
    dark = np.where(press > 0.5, thick, np.where(press > -0.7, thin, a))
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    s = im.width / 1920
    away = ((xx / s - face[0]) / face[2]) ** 2 + ((yy / s - face[1]) / face[3]) ** 2 > 1
    key = a[..., 1] - np.maximum(a[..., 0], a[..., 2])
    ink = (dark.max(-1) < 60) & away & (key < 40)
    a = np.where(ink[..., None], dark, a)
    # 초록 걷어내기: 화소 = α·인물 + (1-α)·초록
    key = a[..., 1] - np.maximum(a[..., 0], a[..., 2])
    al = np.clip(1 - np.maximum(0, key - 6) / 235, 0, 1)
    rgb = (a - (1 - al)[..., None] * np.array([0, 255, 0])) / np.maximum(al, 0.05)[..., None]
    rgb = np.clip(rgb, 0, 255)
    rgb[..., 1] = np.minimum(rgb[..., 1], np.maximum(rgb[..., 0], rgb[..., 2]) + 6)
    al = np.where(al < 0.06, 0, al)
    out = np.dstack([rgb * (al > 0)[..., None], al * 255]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA').resize((W, H), Image.LANCZOS)


def line(im, seed):
    al = np.asarray(im)[..., 3] / 255
    solid = al > 0.5
    lab, n = nd.label(solid)  # 튄 먹방울은 굵히지 않는다
    big = np.isin(lab, 1 + np.flatnonzero(nd.sum(solid, lab, range(1, n + 1)) > 900))
    d = nd.distance_transform_edt(~big)
    soft = nd.gaussian_filter(big.astype(np.float32), 9)
    gy, gx = np.gradient(-soft)
    side = (gx * 0.55 + gy * 0.85) / (np.hypot(gx, gy) + 1e-4)  # 달이 왼쪽 위 → 오른쪽 아래가 굵다
    press = np.clip(0.8 + 0.42 * side + 0.55 * noise(al.shape, 34, seed) + 0.10 * noise(al.shape, 5, seed + 1), 0.12, 2.3)
    return Image.fromarray(np.clip(d / press / 40 * 255, 0, 255).astype(np.uint8), 'L').resize((W // 2, H // 2), Image.BILINEAR)


def job(a):
    i, (name, face) = a
    im = cut(os.path.join(sys.argv[1], f'{name}__v1.png'), face)
    im.save(os.path.join(OUT, f'{name}.webp'), quality=88, method=5)
    line(im, 10 + i * 3).save(os.path.join(OUT, f'{name}-line.png'), optimize=True)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with Pool(4) as pool:
        pool.map(job, enumerate(JOBS.items()))
    bg = Image.open(os.path.join(sys.argv[1], 'stage__v1.png')).convert('RGB').resize((1920, 1080), Image.LANCZOS)
    bg.save(os.path.join(OUT, 'stage.jpg'), quality=86)
