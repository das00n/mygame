# 캐릭터 표현 방식 — 왜 납작해 보였고, 다른 게임은 어떻게 세우나 (2026-12-25)

> 계기: 디자이너 「일반적인 게임과 비교했을 때 그림체나 각도가 너무 단순하고 2차원적이라는 것을 납득하고 게임에 캐릭터가 표현되는 방식을 더 찾아서 참고해야 할 것 같다. 이 분위기를 나타내는데 적절한 엔진이나 스킬, 깃허브 공개 레포가 있는지도 찾아봐야 한다」
> 관계: [화풍 결정](15-style-references.md) §3 · [AI 그림 서비스](16-ai-art-services.md) · [표현 설계](10-presentation.md)(안 A 측면 무대) · [화풍 연구](13-style-study.md) §3.4(엔진)
> 게임 화면은 Steam 상점 스크린샷을 이 작업 환경에서 보기만 했다. 레포에 넣지 않았고 이미지 서비스에 올리지도 않았다.

---

## 0. 결론

1. **지적이 맞다.** 전투 시안의 영웅 키는 화면 높이의 약 19%다. 견준 게임은 28~42%다(§1).
2. **원인의 큰 몫은 지시문이었다.** 우리 화풍 규칙이 「평면 종이 조각 · 옆에서 본 무대 · 그늘은 한 단계뿐 · 화면에 비해 작게 · 곧게 선 자세」를 요구했다. 같은 모델에서 이 규칙만 바꾸자 자세 · 깊이 · 크기가 달라졌다(§3).
3. **엔진 때문이 아니다.** Darkest Dungeon 1편은 2D 그림을 Spine으로 움직인 게임이다. 엔진은 지금 것(PixiJS v8 + Spine)을 유지하고, 빛 · 카메라 · 층을 더한다(§4).
4. 첫 시험에서는 입체감을 얻는 대신 종이 오림의 고유함을 잃었다(§3.3). 자세 인형 · 유물 사진 · 질감 견본을 따로 넣자 포수 한 장에서 둘을 함께 얻었다(§3.4).

## 1. 다른 게임은 캐릭터를 어떻게 세우나

Steam 스크린샷에 10% 눈금을 겹쳐 눈으로 쟀다. 게임마다 화면 한두 장이라 ±3%쯤 틀릴 수 있다.

| 게임 | 대기 때 키 (화면 높이의 %) | 공격 순간 | 각도 · 자세 | 명암 | 바닥 · 깊이 |
|---|---:|---|---|---|---|
| Darkest Dungeon | 약 28 | 허벅지 위로 다가감, 나머지는 흐림 | 4분의 3, 구부정한 준비 자세 | 검정 덩어리가 몸의 절반 | 좁은 바닥, 어두운 앞 테두리 |
| Darkest Dungeon II | 약 32 | 화면 높이의 절반, 잘려 나감 | 4분의 3, 앞뒤로 겹침 | 검정 덩어리 + 색 있는 테두리 빛 | 3D 무대, 앞 나뭇가지 가림 |
| Griftlands | 약 42 | 제자리에서 붙음 | 4분의 3, 무릎 꿇기 · 겨누기 등 저마다 다름 | 두 단계, 안개색으로 묶음 | 물러나는 바닥, 앞뒤 엇갈림 |
| Slay the Spire 2 | 20~33 | 큰 동작 그림으로 바뀜 | 4분의 3, 강한 기울기 | 두세 단계 | 물러나는 널마루 |
| 리버스: 1999 | 약 28 | (화면에서 확인 못 함) | 4분의 3 | 등 뒤 창에서 오는 빛 하나 | 반사되는 바닥 |
| 크로노 아크 | (적만 크게 보임) | 반신이 화면을 가득 채움 | 뒤 비스듬히 | 폭발 빛이 몸을 비춤 | 흐린 배경 |
| **저승굿 전투 시안(12-11)** | **약 19** | 없음 | 정면에 가까운 4분의 3, 곧게 섬 | 한 단계, 고른 빛 | 평면 띠, 한 줄 |

HD-2D(Octopath Traveler II), 위에서 본 3D(Hades II · Ravenswatch), 실사 3D(Kunitsu-Gami · Clair Obscur)도 봤다. 캐릭터가 작아지거나 제작 방식이 통째로 바뀌므로 기준으로 삼지 않는다.

**공통으로 하는 것** — 3D냐 2D냐보다 이 여섯이 납작함을 가른다(판단).

1. 대기 자세부터 몸을 틀고 무게를 한쪽 다리에 싣는다. 차려 자세가 없다.
2. 키가 화면 높이의 3분의 1 안팎이다.
3. 빛은 하나이고, 그늘을 크게 묶는다.
4. 바닥이 뒤로 물러나고 인물이 앞뒤로 엇갈린다.
5. 맨 앞에 어두운 것(가지 · 기둥 · 풀)이 화면 끝을 가린다.
6. 공격 순간에는 카메라가 다가가고 나머지는 흐려진다. 이때 쓰는 그림은 따로 그린 한두 장이다.

제작 방식: Darkest Dungeon은 Photoshop으로 그려 Spine으로 움직였고, 측면 시점은 에셋을 줄이고 캐릭터에 집중하려고 골랐다([80.lv](https://80.lv/articles/red-hook-studios-talks-about-the-creation-of-darkest-dungeon)). II는 손그림 텍스처를 입힌 3D 리그로 옮겼다([PC Gamer](https://pcgamer.com/interview-darkest-dungeon-2s-new-3d-look-monsters-the-narrator-and-its-surprising-aspirational-spirit)). Hades는 2D 원화를 바탕으로 3D 모델을 만든다([Game Developer](https://gamedeveloper.com/art/learn-how-supergiant-brought-i-hades-i-hand-painted-characters-to-life)).

### 1.1 종이로 입체감을 내는 게임 (2026-12-25)

종이 · 공작 느낌의 게임 12편을 Steam 스크린샷으로 봤다(편마다 4장). 그림은 레포에 넣지 않았다.

| 게임 | 입체감을 만드는 방법 | 가져올 것 | 가져오지 않을 것 |
|---|---|---|---|
| [Papetura](https://store.steampowered.com/app/593640) | 얇은 종이 뒤에서 빛이 비쳐 나오고, 인물은 그 앞의 검은 형체다 | 소매 · 치마 · 부채 끝으로 비치는 촛불 | 한 색으로 덮인 갈색 화면 |
| [Hirogami](https://store.steampowered.com/app/3135840) | 외곽선이 거의 없다. 접힌 면마다 밝기가 달라 덩어리가 보이고, 망토는 뾰족한 조각이 겹친다 | **인물 만드는 법의 가장 가까운 참고** | 종이접기 동물 꼴, 밝고 높은 채도 |
| [Paper Cut Mansion](https://store.steampowered.com/app/1004370) | 붉은 빛과 청록 빛이 맞서고, 창살 그림자가 바닥에 길게 눕는다 | 색이 다른 두 빛, 바닥에 떨어지는 그림자 | 위에서 본 시점, 손글씨 낙서 |
| [Shady Part of Me](https://store.steampowered.com/app/1116580) | 문틈의 빛 한 줄기만 밝고 나머지는 어둠에 묶인다 | 밝은 면을 좁게 쓰는 법 | 작은 인물, 빗금 질감 |
| [A Juggler's Tale](https://store.steampowered.com/app/1252830) | 남보라 밤에 주황 등불 하나, 맨 앞은 검은 덤불 | 우리 색 · 앞 가림과 가장 닮은 무대 | 실로 매단 인형, 작은 인물 |
| [Lumino City](https://store.steampowered.com/app/205020) | 두께가 보이는 판지, 조각끼리 떨어지는 그림자, 얕은 초점 | 종이의 두께와 층 그림자 | 장난감 같은 색 |

나머지 여섯(The Plucky Squire · Wytchwood · Born of Bread · Projection: First Light · Paper Trail · Foretales)은 평면 그림이거나 인물이 작아 이 문제에는 도움이 적었다.

**본 것**: Paper Cut Mansion은 인물에 검은 선을 쓰지만, 나머지는 굵은 외곽선에 기대지 않는다. 덩어리는 **접힌 면의 밝기 차 · 조각 사이의 그림자 · 종이를 뚫고 나오는 빛**이 만든다. v2 지시문에는 앞의 둘만 있고 마지막 것이 없었다.

**없는 것**: 이 가운데 종이 인물을 화면의 3분의 1 크기로 세워 힘 있는 전투 자세를 보여 주는 게임은 없었다(본 화면 안에서). 그만큼 구별되는 자리이지만, 된다는 전례도 아직 못 찾았다.

### 1.2 종이로 만든 인물 (2026-12-25)

다른 세션이 그림 18점을 골라 보냈고, 그 세션이 꼽은 상위 다섯을 이 세션에서 다시 열어 봤다. 나머지 13점은 다시 보지 않았다. ArtStation은 접속 확인, Pinterest는 로그인 창에서 막혔다. 그림은 레포에 넣지 않았고 이미지 서비스에도 올리지 않는다.

| 순서 | 작품 | 가져올 것 | 가져오지 않을 것 |
|---:|---|---|---|
| 1 | 늑대 인물 「Wulver」, Morgana Wallace([기사](https://www.thisiscolossal.com/2015/09/new-mythical-cut-paper-collages-by-artist-morgana-wallace/)) | 납작한 종이만으로 무게가 실린 자세: 관절마다 조각을 나누고 굽힌 다리에 무게를 싣는다 | 흰 배경, 고른 빛 |
| 2 | 「The Red King」 · 「Necromancer」, 같은 작가(같은 기사) | 겉옷 · 안감 · 띠를 색이 다른 종이로 겹치고 한 방향으로 날린다. 무복 · 철릭에 바로 맞는다 | 여러 강조색, 빽빽한 문양 |
| 3 | 「The Monkey King」, Sher Christopher([소개 글](https://vsemart.com/paper-sculptor-sher-christopher/)) | 낮게 숙인 몸과 머리 위로 넘긴 팔, 접은 주름이 만드는 큰 옷자락 | 실물 인형 사진 같은 느낌, 경극 분장 |
| 4 | 달리는 사람, John Ed De Vera([기사](https://www.thisiscolossal.com/2018/12/paper-illustrations-by-john-ed-de-vera/)) | 앞쪽 팔다리일수록 높이 띄워 그림자를 넓힌다 | 매끈하고 밝은 광고 느낌 |
| 5 | 게임 [Cutout](https://store.steampowered.com/app/3792130/Cutout/) | 남색 밤에 촛불 하나만 따뜻한 무대 | 납작하고 선이 많은 인물 |

보내온 순서에서는 「The Monkey King」이 1위였다. 자세와 부피는 가장 세지만 입체 조각을 찍은 사진이라, 그대로 따라가면 인형 사진이 된다. 평면 그림으로 옮기기 쉬운 앞의 둘을 위로 올렸다(판단).

**v2 지시문에 없던 규칙 셋** — 다음 시험에 넣는다. 지시문에는 작품 · 작가 이름을 쓰지 않는다.

1. 층의 높이를 다르게 한다. 보는 쪽에 가까운 팔다리는 높이 떠서 그림자가 넓고 부드럽고, 먼 쪽은 좁고 또렷하다.
2. 겉옷 · 안감 · 띠는 저마다 다른 색 종이로 겹치고, 옷자락과 띠는 한 방향으로 크게 날린다.
3. 어깨와 골반을 반대로 기울이고, 손과 무기를 긴 사선 하나로 잇는다.

## 2. 바꾼 표현 규칙 (제안 — 디자이너 확인 전)

| 항목 | 지금까지(12-11) | 바꾼 규칙 |
|---|---|---|
| 키 | 화면에 비해 작게 | 대기 때 화면 높이의 33% 안팎 |
| 각도 | 옆에서 본 무대 | 몸통 4분의 3, 허리 높이에서 살짝 올려다봄 |
| 자세 | 곧게 섬 | 영웅마다 다른 준비 자세, 무게는 한쪽 다리 |
| 명암 | 그늘 한 단계 | 빛 하나, 밝은 면은 3분의 1 이하, 나머지는 어두운 덩어리 |
| 테두리 빛 | 없음 | 차가운 달빛 한쪽 + 따뜻한 불씨 · 촛불 |
| 바닥 | 짙은 평면 띠 | 한 점으로 모이는 바닥, 앞뒤 엇갈림 |
| 앞 가림 | 옅은 실루엣 겹 | 초점 나간 어두운 앞 물건 |
| 공격 | 없음 | 다가간 반신 그림 + 배경 흐림 |

그대로 두는 것: 남색 밤의 색조, 붉은 주황 하나, 고운 종이 질감, 안개, 먹은 한 획, 의식의 정적.

설정 시트(정면 · 3/4 · 뒷모습)는 곧게 선 자세로 둔다. 시트는 인물을 고정하는 도면이고, 화면에 나가는 그림은 이 규칙으로 따로 그린다.

## 3. 시험 — 포수와 전투 무대 (2026-12-25)

- 도구: Nano Banana 3. 고른 까닭은 같은 인물을 유지해야 하고, 이 환경에서 바로 부를 수 있어서다(§5).
- v1 입력: 포수 시트 v2(인물 기준). 무대는 12-11 전투 시안도 함께 넣었다. 만신 기준 그림은 뺐다 — 차림이 다른 영웅에게 옮아 붙는 문제가 있었다([16 §4](16-ai-art-services.md)).
- v2 입력: 포수 시트 + v1(자세 · 구도) + 만신 기준 그림(선 · 질감만). 재시도 1회다.
- 지시문 `tools/art/screens/express.json`(v2), 결과 · v1 지시문 `docs/design/ai-lab/express/manifest.json`, 검수 [review.md](design/ai-lab/express/review.md).

### 3.1 얻은 것

이름을 가리고 출시작과 섞어 검수했다(30점 만점).

| 화면 | 합계 | 깊이 | 자세 | 빛 | 개성 |
|---|---:|---:|---:|---:|---:|
| 저승굿 12-11 시안 | 9 | 2 | 1 | 1 | 3 |
| **저승굿 새 무대 v1** | **17** | **4** | **3** | **2** | **2** |
| 리버스: 1999 | 18 | 4 | 2 | 4 | 3 |
| Griftlands | 21 | 4 | 4 | 2 | 4 |
| Darkest Dungeon II | 26 | 3 | 4 | 5 | 5 |

표현 규칙만으로 납작함은 크게 줄었다. 검수 에이전트가 한 번 매긴 점수라 흐름만 본다.

### 3.2 잃은 것

종이 오림 질감이 사라지고 굵은 외곽선의 서양 만화체가 됐다. 개성 점수가 3에서 2로 내려갔다.

### 3.3 아직 못 푼 것 — 입체감과 고유한 화풍을 함께

- v2에서 둘을 합치려 했으나, **구도 참고로 넣은 v1을 모델이 거의 그대로 베꼈다.** 무대는 바뀌지 않았고 대기 자세는 선만 가늘어졌다.
- 그런데 공격 v2의 **총구 불꽃과 연기는 겹친 종이 조각이 됐다.** 입체감과 종이 오림이 함께 갈 수 있다는 첫 증거다.
- 배운 것: 완성된 그림을 구도 참고로 넣으면 그리는 방식까지 따라온다. 자세만 넘기려면 **그리는 방식이 없는 것**(회색 3D 인형이나 검은 실루엣)을 넣어야 한다. [16 §4](16-ai-art-services.md)의 「자세 인형」이 필요한 까닭이 하나 늘었다.
- 총의 꼴은 글로 두 번 시켜도 고쳐지지 않았다. 실물 사진 참고가 필요하다.

### 3.4 두 방식 나란히 — 겹친 종이와 굵은 먹선

같은 포수 · 같은 자세 · 같은 총을 그리는 방식만 바꿔 뽑았다. 결과 `docs/design/ai-lab/styles/`(`posu-paper__v2.jpg` · `posu-ink__v1.jpg`), 지시문 `tools/art/screens/styles.json`, 검수 [review.md](design/ai-lab/styles/review.md).

- **겹친 종이가 입체감과 종이 오림을 함께 얻었다**(§3.3에서 못 푼 것). 검수는 겹친 종이를 「손보면 통과」, 굵은 먹선을 「다시 뽑기」로 봤다. 먹선은 자세와 작은 크기에서 낫지만 흔한 역사 만화로 읽힌다.
- 통한 것 셋:
  1. 자세는 회색 인형으로 넘긴다(`tools/art/screens/pose.cjs`). 자세만 따라오고 그리는 방식은 따라오지 않았다.
  2. 총은 유물 사진으로 넘긴다. 글로 두 번 실패한 꼴이 한 번에 바뀌었다. 시트의 서양식 총은 먼저 지웠다.
  3. 방식은 **견본 조각**으로 넘긴다. 글만 준 v1은 매끈한 색면이 됐고, 공격 v2의 불꽃 · 연기만 잘라 넣은 v2에서 종이 층이 생겼다.
- 남은 것: 앞손과 화승의 엉킴, 남색 바탕에 묻히는 옷, 러시아식으로 읽히는 털모자(시트에서 고친다), 작게 보면 상처 같은 가슴의 붉은 빛.

## 4. 엔진 · 스킬 · 공개 레포

### 4.1 엔진 — 지금 것을 유지한다 (추천)

| 안 | 얻는 것 | 치르는 것 |
|---|---|---|
| **PixiJS v8 + Spine 유지** (추천) | 규칙 엔진 · 화면 · 슬라이스가 그대로 산다. Spine에 PixiJS v8용 공식 런타임이 있다([Esoteric](https://esotericsoftware.com/blog/spine-pixi-v8-runtime-released)) | 법선 맵 조명, 다가가는 카메라, 배경 흐림을 직접 짠다 |
| Godot 4 이전 | 2D 조명 · 법선 맵이 기본으로 있고, Spine 공식 런타임에 법선 맵 예제가 있다([spine-godot](https://eu.esotericsoftware.com/spine-godot)). Slay the Spire 2가 Godot이다([PC Gamer](https://pcgamer.com/games/card-games/slay-the-spire-2-ditched-unity-for-open-source-engine-godot-after-2-years-of-development)) | TypeScript 규칙 엔진 · 시뮬 · 화면을 옮겨야 한다. 확장판 Spine의 내보내기 문제를 말하는 사용자 글이 있다 ⚠️ |
| 3D(Unity · Unreal) | Darkest Dungeon II 같은 카메라와 조명 | 엔진과 제작 방식을 함께 바꾼다([13 §3.2](13-style-study.md)) |

납작함은 그림 · 배치 · 빛의 문제이고(§1), 셋 다 PixiJS에서 할 수 있다(판단 — 조명은 아직 시험 전). 지금 엔진을 옮기면 그림은 그대로 납작하고 일만 는다.

**법선 맵 조명을 쓸 때**: 그림에 그늘을 미리 그려 넣으면 조명과 부딪친다([Unity Dragon Crashers](https://blog.unity.com/en/games/2d-art-creation-in-dragon-crashers)). §2 규칙은 그늘을 그려 넣는 쪽이므로, 조명은 테두리 빛 · 불빛 색 · 섬광만 얹는다(판단).

**Spine 값**: Professional 379달러(표시가 449달러에서 할인), 연매출 50만 달러 이상이면 Enterprise 기본 2,499달러 + 사용자당 379달러([Spine 구매](https://esotericsoftware.com/spine-purchase), 2026-12-25 확인). 무료 대안은 [16 §1.3](16-ai-art-services.md)의 Keyframe.it.

### 4.2 공개 레포 (별 수는 2026-12-25 GitHub 검색)

| 레포 | 별 · 라이선스 | 무엇 | 우리에게 |
|---|---|---|---|
| [shitagaki-lab/see-through](https://github.com/shitagaki-lab/see-through) | 6.4천 · Apache-2.0 | 애니풍 캐릭터 한 장을 가려진 곳까지 채워 최대 23층 PSD로 나눈다(SIGGRAPH 2026) | **먼저 시험.** AI 그림을 움직이게 하는 가장 큰 고비를 푼다. NVIDIA GPU가 필요하지만 [무료 데모](https://huggingface.co/spaces/24yearsold/see-through-demo)가 있다(로그인, 하루 1~2장). 무기를 든 자세에서 되는지는 모른다 |
| [aldegad/sprite-gen](https://github.com/aldegad/sprite-gen) | 4.8천 · Apache-2.0 | 그림 한 장에서 동작별 프레임과 아틀라스를 뽑는 Claude · Codex 스킬 | 예비. 프레임 방식이라 부위 리그와 다르다. 걷기 · 달리기는 스스로 시험 단계라고 밝힌다 |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 1.8만 · Apache-2.0 | 게임 개발 스킬 82개 | `pixijs-rendering`(PixiJS 8.23)과 `game-feel`만 볼 만하다. 전부 깔 필요는 없다. 설치 전에 내용을 읽는다 |
| [dobrado76/pixi-lights-and-shadows](https://github.com/dobrado76/pixi-lights-and-shadows) | 14 · MIT | PixiJS 법선 맵 조명 · 그림자 데모 | 셰이더 참고용. PixiJS 7용이라 그대로는 못 쓴다 |
| [htdt/godogen](https://github.com/htdt/godogen) | 7.9천 · MIT | Godot · three.js 등으로 게임을 만들게 하는 스킬 | 쓰지 않는다. PixiJS를 다루지 않는다 |
| jaisurya-dev-art/rigby2d · iamgatz/Bone-2D | 712 · Apache-2.0 / 122 · MIT | 공개 2D 뼈대 편집기 | 이름과 설명만 봤다. Spine이나 Keyframe.it이 막히면 본다 |

수묵 · 종이 셰이더는 쓸 만한 공개 레포를 찾지 못했다(별 10개 미만뿐). claude.ai 스킬 목록에도 게임 그림용은 없었다.

## 5. 캐릭터 시트 서비스 — 많이 쓰는 것과 잘하는 것

**가장 많이 쓰는 것**: Midjourney. GDC 2026 조사에서 이미지 · 영상 생성 도구 가운데 가장 많이 쓰인다(17%, 다음은 Adobe Generative Fill 13%)([Game Developer](https://www.gamedeveloper.com/business/one-third-of-game-workers-use-generative-ai-but-half-think-it-s-bad-for-the-industry)). 그림 전체를 물은 것이고, 캐릭터 시트만 따로 잰 통계는 찾지 못했다.

**같은 사람을 유지하며 고쳐 그리는 품질**: 이미지 편집 순위에서 Nano Banana Pro 1249, Nano Banana 2 1239, GPT Image 2 1238점으로 앞 셋의 차이가 작다([Lumenfall](https://lumenfall.ai/arena/image-editing), 2026-12-11). 우리가 쓰는 Nano Banana 3은 상위 10위에 이름이 없었다. 새 그림을 그리는 순위에서는 GPT Image 2.5 · 2.6이 앞선다([Artificial Analysis 사본](https://benchmarklist.com/arenas/artificial_analysis_text_to_image/), 2026-12-18). 순위표마다 1위가 다르다.

| 쓰임 | 서비스 | 까닭 |
|---|---|---|
| 레퍼런스 찾기 · 화풍 탐색 | **Midjourney** | 한 장의 완성도와 분위기가 좋다는 평이 많다. 같은 인물 유지는 약하다는 평이 많다. V8부터는 참고 그림 최대 4장을 받는 Edit Model이 그 일을 맡는다고 한다 ⚠️(공식 문서를 직접 열지 못했다) |
| 같은 인물의 시트 · 자세 · 고치기 | **Nano Banana** 또는 GPT Image | 위 편집 순위. Nano Banana는 이 환경에서 바로 부른다 |
| 우리 화풍 고정 · 대량 | **Scenario** | 화풍 모델 학습에 강하다는 평([itechguides](https://www.itechguides.com/ai-character-generators-that-keep-game-characters-consistent/) ⚠️). Nano Banana 결과로 학습시키지 않는다([16 §0](16-ai-art-services.md)) |

비교 글은 대부분 업체나 제휴 글이라 믿음이 약하다.

## 6. 다음

1. **화풍 갈래를 정한다**(디자이너): 겹친 종이(추천)와 굵은 먹선을 §3.4의 두 그림으로 고른다.
2. ~~자세 인형으로 다시 시험~~ 했다(§3.4). 고른 방식으로 포수의 머리쓰개를 바로잡고 손 · 자락 · 바탕 대비를 고친다.
3. 통과한 포수 한 장을 see-through 데모에 넣어, 무기를 든 자세도 층으로 나뉘는지 본다(로그인이 필요해 디자이너가 돌린다).
4. 나뉜 그림으로 PixiJS 슬라이스에 대기 · 공격 다가가기 · 배경 흐림 · 불빛을 넣어 본다. 여기까지 되면 나머지 영웅으로 넓힌다.

## 변경 기록

| 날짜 | 변경 |
|---|---|
| 2026-12-25 | §3.4 겹친 종이와 굵은 먹선 비교 시험, §6 갱신 |
| 2026-12-25 | §1.2 종이로 만든 인물 다섯 점과 규칙 셋, §1.1의 외곽선 문장 바로잡음 |
| 2026-12-25 | §1.1 종이로 입체감을 내는 게임 12편 관찰, §6 다음 시험에 반영 |
| 2026-12-25 | 첫 판. 게임 화면 비교, 표현 규칙 제안, 포수 · 전투 무대 시험, 엔진 · 공개 레포 · 시트 서비스 조사 |
