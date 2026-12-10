# 동시대 시각 레퍼런스 — 「저승굿」 아트 디렉션

> 작성 2026-12-07 · 상태: **조사 완료 — 화풍을 고르기 전에, 실제 작품으로 "좋은 그림"의 기준을 모은 목록**
> 계기: 디자이너가 코드로 그린 시안 10종(s0~s9: 민화 평면색 · 그림자극 · 굵은 먹선 · 카툰 · 픽셀 · 애니메 · 3D 툰 · 3D 사실 · 종이 공예 등)을 모두 물렸다. 까닭은 **"손으로 만든 진짜 결이 없다"** 였다([시안 판정](../../design/style-study/gallery-verdict.json)). 그래서 이번에는 그리지 않고, 실제로 잘 만든 작품을 링크로 모았다.
> 관계: [화풍 연구](../../13-style-study.md)(갈래 15 · 제작 비용 · Steam 시장 수치 — 여기서 되풀이하지 않는다) · [표현 조사](../presentation-reference.md)(덱빌더 13종 화면 · 한국 모티프 9가지) · [무속 매체 리뷰](../lore/media-references.md)(웹툰 · 영화 · 게임의 무속 묘사) · [그래픽 슬라이스](../../12-graphic-slice.md)
> 표기: ⚠️ = 확인 못 함 또는 출처끼리 다름 · (판단) = 이 문서의 평가, 출처 없음 · (관찰 못 함) = 그림을 직접 보지 못했고 글 출처도 화풍을 말하지 않음
> 확인 방법: 게임은 Steam 상점 API(2026-12-07 조회 — 개발사 · 출시일 · 리뷰 수), 영화 · 애니는 영화제 기록 · 공식 페이지 · 위키백과 · 보도. **「생김」 칸은 출처 글과 공식 설명을 요약한 것이다 — 그림은 링크로 직접 볼 것.**
> 원칙: **저장소에는 링크만 남긴다. 이미지 · 스크린숏 파일은 저장소에 두지 않는다.** 2026-12-08부터 비공개 레퍼런스 보드에만 작품마다 화면 2장을 싣는다(주소 · 권리자 · 출처는 [contemporary-images.json](contemporary-images.json)). 개인 이름 대신 스튜디오 · 작품명을 쓴다(널리 알려진 감독 · 스튜디오는 예외).
> 적합도(1~5, 판단): 애도 · 해원 · 민속 공포 톤에 맞는가 + 측면 카드 전투 화면에서 쓸모가 있는가.

---

## 0. 한눈에

### 0.1 방향 요약

7개 방향은 모두 **실제 작품이 "이렇게 하면 좋아 보인다"를 이미 증명한** 것만 골랐다. 점수는 모두 (판단)이다. 소규모 제작은 높을수록 작은 팀이 하기 쉽다는 뜻이다.

| # | 방향 | 핵심 레퍼런스 | 톤 | 전투 가독성 | 소규모 제작 | 흉내로 보일 위험 | 쓰임 |
|---|---|---|---:|---:|---:|---|---|
| **A** | **한국 손그림 — 연필선 + 담채** | 「무녀도」 · 「오늘이」 · 「가구야 공주 이야기」 · Slay the Princess | **5** | 4 | 4 | 낮음 | **추천 1** — 전면 화풍 |
| **B** | **민속 도상 양식화 — 판화선 · 평면색** | 「Song of the Sea」 · 「Wolfwalkers」 · Pentiment · The Mooseman · The Banner Saga | 4 | **5** | 4 | 중(Cartoon Saloon) | **추천 2** — 형태 문법 |
| **C** | **종이 · 한지 · 공예 재료** | 「모노노케」(2007) · Paper Ghost Stories · 「Kubo」 · Nishan Shaman · Phonopolis · Ghostwire: Tokyo | 4 | 3 | 4 | 중(종이 게임이 많다) | **추천 3** — 재료 층 |
| D | 어두운 먹선 · 민속 공포 | Darkest Dungeon 1·2 · Mundaun · Detention · Firework · Black Book | **5** | **5** | 4 | **높음(DD)** | 실루엣 가독성 원리만 |
| E | 수묵담채 — 먹 번짐 · 여백 | Okami · Mirages of Winter · 「山水情」 · 「中国奇谭」 · Eastern Exorcist | 4 | 2 | 3 | **높음(범동아시아)** | 먼 배경 · 막간 · VFX만 |
| F | 애도의 부드러운 2D — 수채 · 손 애니 | Spiritfarer · GRIS · Neva · Kena | **5** | 3 | 2 | 중(코지 톤) | 해원 연출 · 원귀 원칙만 |
| G | 페인터리 일러스트 2.5D | Hades I·II · Child of Light · Hollow Knight · Nine Sols · Bō | 3 | 4 | 3 | **높음(장르 주류)** | 대화 초상만 |

### 0.2 발견 6가지

| # | 발견 | 근거 | 우리에게 |
|---|---|---|---|
| R1 | **손맛 = 지우지 않은 재료의 흔적이다.** 잘 만든 작품은 연필 구성선 · 색 번짐 · 종이 결 · 판지 · 판화 칼자국을 일부러 남긴다 | Wolfwalkers는 구성선을 "일부러" 남겼다. 「가구야 공주」는 남은 연필선 · 색 번짐을 둔다. 「모노노케」는 실제 화지를 화면 필터로 썼다. Mundaun은 텍스처를 전부 연필로 그렸다. Phonopolis는 세트를 실제 판지로 만들었다. 「무녀도」는 종이에 연필로 그렸다(디지털 약 10%) | 코드로 그린 시안에는 이 흔적이 없었다. 다음 시안은 **실물 재료 → 스캔**이 조건이다 |
| R2 | **해원을 그림으로 보여 준 선례는 애니메이션에 많다** | 「모노노케」 형(形) · 진(真) · 리(理), 「犬王」(원령의 이야기를 노래로), 「Song of the Sea」(봉인한 감정 병을 노래로 깸), Spiritfarer(실제 누군가였던 넋을 배웅), Ghostwire(종이 인형에 넋을 담아 보냄), 감로탱(고혼 → 의례 → 위로 인도) | 게임 화면 문법으로 옮길 재료는 충분하다(§2.3) |
| R3 | **한국 무속을 손그림으로 그린 기준점은 애니메이션이고, 게임 쪽은 비어 있다** | 「무녀도」(안시 2020 수상) · 「오늘이」(2003). 2025~27년 K-민속 게임 10여 종은 픽셀 · 탑다운 액션 · 추리가 대부분이다. 「Mudang」은 일부 아트에 생성형 AI를 썼다고 밝혔다 | "손으로 만든 결 + 애도"는 빈자리다(§2.2) |
| R4 | **수묵은 그 자체로 한국을 말하지 않는다** | 「Mirages of Winter」는 '한국 수묵'으로 알려졌지만, Steam 설명은 "스미에(墨絵) 세계 · 도교와 선(禪)"이다. 한국과의 고리는 대금 음악뿐이다(App Store · Epic 설명) | 먹을 쓰려면 한국 근거(진경산수 · 무신도 구름 · 감로탱)를 따로 세워야 한다 |
| R5 | **덱빌더는 덜 회화적일수록 잘 읽힌다** | StS2 "더 선명하고 덜 회화적", Monster Train 2는 더 밝고 양식화해 혼잡한 순간의 가독성을 높였다는 평, Cobalt Core는 픽셀 제약이 화면을 비웠다 | **배경에 손맛을 싣고, 인물 · 의도 · 숫자는 평면으로 둔다** |
| R6 | **선의 종류로 세계를 가를 수 있다** | Wolfwalkers: 마을은 목판화처럼 각진 굵은 선, 숲은 연필 · 목탄의 둥근 선. 주인공이 늑대가 될수록 선이 숲 쪽으로 바뀐다 | 영웅(이승 · 꼭두 칼선)과 원귀(저승 · 넋전 번짐선)를 선으로 가른다. **해원이 진행될수록 원귀의 선을 부드럽게** 하면 상태가 화풍으로 읽힌다 |

### 0.3 추천 3 (자세히는 §3)

1. **A 한국 손그림 — 연필선 + 담채.** 시안이 물린 까닭("손 결이 없다")을 정면으로 푼다. 「무녀도」가 무당 · 굿 · 비극을 이 언어로 이미 그렸다.
2. **B 민속 도상 양식화 — 두 선 체계.** 7개 방향 중 가독성이 가장 높다. 「Song of the Sea」는 평면 도상으로도 애도가 된다는 것을 보여 준다. 선의 변화가 해원 상태를 보여 준다.
3. **C 종이 · 한지 재료 층.** 전면 화풍이 아니라 A · B 위에 얹는다. 넋전 · 지전 · 지화가 곧 재료다. 「모노노케」의 형 · 진 · 리는 해원 조건 UI의 본보기다.

→ 합치면 **"연필 · 먹선으로 그린 평면 도상이 실제 한지 위에 선다"** (판단).

---

## 1. 방향별 레퍼런스

각 표의 열: **작품 · 기본**(연도 · 만든 곳 · 매체 · 링크) · **생김**(출처 요약, 1~2줄) · **빌릴 것** · **피할 것** · **쓰임**(영웅 · 원귀 · 배경 · 카드 · UI · VFX) · **적합**.

### A. 한국 손그림 — 연필선 + 담채 (「무녀도」식)

> 종이에 연필로 그린 선을 지우지 않고, 옅은 물감과 거친 붓 배경을 깐다. 손맛이 선 자체에 있다.

| 작품 · 기본 | 생김 | 빌릴 것 | 피할 것 | 쓰임 | 적합 |
|---|---|---|---|---|---:|
| **「무녀도」 The Shaman Sorceress** — 2018 부산국제영화제 첫 공개 · 안시 2020 경쟁(콩트르샹) 심사위원 특별상 · 수정을 거쳐 국내 개봉 2021-11-24 · 연필로 명상하기(안재훈 감독, 네 번째 극장 장편) · 장편 뮤지컬 애니 · [안시 수상 기록](https://www.annecyfestival.com/about/archives/2020/award-winners/film-index:film-20203143) · [Jakarta Post](https://www.thejakartapost.com/life/2020/06/22/the-shaman-sorceress-wins-at-annecy-animation-fest) · [코리아타임스(다음)](https://v.daum.net/v/20211124182723531) · [서울신문 인터뷰](https://m.seoul.co.kr/news/2021/11/23/20211123023004) · [주간경향 리뷰](https://weekly.khan.co.kr/article/202111221340251) | 김동리 원작. 무당 모화와 기독교로 개종한 아들이 부딪친다. 종이에 연필로 그렸고(디지털 약 10%) "스튜디오가 종이에 연필로 그린 마지막 작품"이다. 첫 장면은 숲속 굿이다. 흰 한복의 모화 뒤로 나뭇가지에 긴 오색 천이 걸려 있다. 모화의 혼란은 소용돌이치는 색과 거친 붓질 배경으로 그렸다 | 굿판의 **천 · 색의 움직임**(오색 천은 해원 VFX 재료가 된다) · 연필선 인물과 거친 붓 배경의 대비 · 감정 상태를 배경 붓질로 보여 주기 | 뮤지컬 · 서정 톤만 따르면 공포가 빠진다 · 모화의 외모는 실제 만신을 바탕으로 했다 — 우리는 **실존 인물 초상을 피한다** · 원작 인물 도상을 그대로 쓰지 않는다 | 영웅(만신) · 배경 · VFX | **5** |
| **「메밀꽃, 운수 좋은 날, 그리고 봄봄」** — 2014-08 개봉 · 같은 스튜디오 · 한국 단편문학 옴니버스 장편 90분. 같은 계열로 「소중한 날의 꿈」(2011)과 「소나기」(2017 개봉 ⚠️ 2016으로 적은 곳도 있다)가 있고, 「무녀도」가 이 '한국 단편문학 프로젝트'의 마지막 작품이다 · [주간경향 리뷰](https://weekly.khan.co.kr/article/201408251915301) · [씨네21 인터뷰(2017)](https://cine21.com/news/view/?mag_id=87922) | 1920~30년대 소설 세 편을 손그림으로 옮겼다. 원작 대사를 살리고 시대 분위기를 그림으로 재현하는 데 공을 들였다 | 근대 이전 한국 **마을 · 장터 · 시골길**을 손그림 배경으로 그릴 때의 기준 → 본진 · 노드 배경 | 문학 교과서 같은 얌전함 · 공포가 없다 | 배경 | 3 |
| **「오늘이」** — 2003 · 이성강 감독 · 단편 애니 16분 · 2004 자그레브 특별상 · 2003 대한민국애니메이션대상 대상 · [왓챠피디아](https://pedia.watcha.com/ko/contents/mOVvg3B) · [논문: 원형신화와 「오늘이」](https://www.koreascience.or.kr/article/JAKO201631261654930.page) | 제주 서사무가 「원천강본풀이」가 바탕이다. 원천강으로 돌아가려는 소녀 오늘이의 여정. 종이 · 엮은 결이 비치는 바탕에 불투명 물감 같은 평면 채색, 둥근 인물(2026-12-08 감독 공식 영상 장면으로 관찰) | **본풀이(무가)를 애니메이션으로 옮긴** 국내 선례 → 원귀 사연을 본풀이 형식으로 들려주는 컷신 · 카드 삽화 | 원천강 · 오늘이는 전통이라 써도 되지만, 이 작품의 해석과 디자인은 피한다 | 원귀 사연 · 이야기 장면 | 4 |
| **「가구야 공주 이야기」** — 2013 · Studio Ghibli(다카하타 이사오 감독) · 장편 애니 · [지브리 공식](https://www.ghibli.jp/works/kaguyahime/) · [위키백과](https://en.wikipedia.org/wiki/The_Tale_of_the_Princess_Kaguya_(film)) · [BFI](https://www2.bfi.org.uk/node/48309) | 수채 배경에 붓 · 연필 같은 선을 얹었다. 남은 연필선 · 색 번짐 같은 "흠"을 일부러 둔다. 감독은 관객이 "그림 속 깊은 실재를 상상하기"를 바랐다. 달아나는 장면에서는 선이 목탄처럼 거칠게 부서진다(리뷰) | **감정이 클수록 선이 거칠어진다** → 원귀가 날뛸 때와 해원 직전의 선 변화 · 여백 많은 담채 배경 | 제작비 51.5억 엔(당시 일본 영화 최고) — 프레임 손그림 전편은 우리 규모가 아니다 · 헤이안 복식 · 지브리 연상 | 원귀 연출 · 배경 | 4 |
| **Slay the Princess — The Pristine Cut** — 2023-10-23 · Black Tabby Games · PC 공포 비주얼 노벨 · [Steam](https://store.steampowered.com/app/1989270/) | "모든 배경 · 스프라이트를 종이에 연필로 그렸다"(Steam). 흑백 연필이 중심 | **연필 원화 → 스캔 → 게임 에셋** 공정이 상업 게임에서 통했다(Steam 리뷰 약 3.4만) | 움직임이 적은 장르 · 흑백이라 정보 색이 없다 | 영웅 · 원귀 초상 | 3 |

- **소규모 제작**
  - 종이에 그린 부품을 스캔해 지금의 컷아웃 리그(PixiJS)에 붙이면 무대 구조는 그대로다. 프레임 손그림은 해원 · 쓰러짐 같은 짧은 순간에만 쓴다 (판단).
  - 연필선은 줄이면 사라진다. 원화를 화면 크기의 2배 이상으로 그리고, 선 굵기 기준을 먼저 정한다 (판단).
  - 「무녀도」 스튜디오도 종이 작업은 이번이 마지막이라고 했다. 종이 공정은 느리다 → 원귀 47 × 부품 수를 먼저 센다.
- **흉내로 보일 위험**: 낮음. 한국 무속을 연필 손그림으로 그린 게임은 찾지 못했다. 다만 "지브리 · 가구야 공주"로 읽히면 일본풍이 된다 → 무복 재질(§2.1 「곡성」의 삼베) · 무구 · 한지 결로 한국을 붙든다.

### B. 민속 도상 양식화 — 판화선 · 평면색 (Cartoon Saloon · Pentiment식)

> 민속 미술의 도상(정면성 · 평면색 · 문양)을 캐릭터 디자인 규칙으로 삼는다. 손맛은 판화 · 목탄 선과 종이 결에서 온다.

| 작품 · 기본 | 생김 | 빌릴 것 | 피할 것 | 쓰임 | 적합 |
|---|---|---|---|---|---:|
| **「Song of the Sea」** — 2014 · Cartoon Saloon(아일랜드) · 장편 애니 · [공식](https://www.cartoonsaloon.ie/irish-animation-studio/feature-films/song-of-the-sea/) · [위키백과](https://en.wikipedia.org/wiki/Song_of_the_Sea_(2014_film)) | 셀키 설화로 그린 **상실과 애도**. 마녀 마카는 아들의 슬픔을 견디지 못해 감정을 빼앗아 돌로 만들고, 자기 감정도 유리병에 봉인한다. 노래로 병이 깨지면 감정이 돌아온다. 대부분 손그림 | **평면 도상으로 애도를 그린** 기준 · "봉인한 감정 = 물건" → 원귀의 한이 깃든 소품(해원 조건 물건) · 노래로 푸는 해원 = 잽이 장단 | 켈트 문양 · 소용돌이 · 둥근 얼굴형 그대로 | 원귀 · VFX · 영웅 | **5** |
| **「Wolfwalkers」** — 2020 · Cartoon Saloon · 장편 애니 · [공식](https://www.cartoonsaloon.ie/irish-animation-studio/feature-films/wolfwalkers/) · [CGW 제작기](https://www.cgw.com/Publications/CGW/2021/Jan-Feb-March-2021/Between-Two-Worlds.aspx) · [befores & afters](https://beforesandafters.com/2020/12/16/wolfwalkers-and-the-art-of-staging-shots/) | **두 선 체계.** 마을은 17세기 목판화처럼 굵고 각진 선, 숲은 연필 · 목탄의 둥근 선이고 구성선을 일부러 남겼다. 주인공의 선은 늑대가 될수록 숲 쪽으로 바뀐다. TVPaint 디지털 붓으로 연필선을 내고, 판화 덩어리는 넓은 펜으로 그려 뒤집었다 | 영웅(이승 · 꼭두 목각)은 각진 칼선, 원귀(저승 · 넋전)는 번지는 연필 · 먹선. **해원이 진행될수록 원귀의 선이 부드러워지면** 상태가 화풍으로 읽힌다 | Cartoon Saloon 고유의 원 · 삼각 실루엣 그대로 → "한국판 Wolfwalkers" | 영웅 · 원귀 · 상태 표현 | **5** |
| **Pentiment** — 2022-11 · Obsidian · PC · 콘솔 · [Steam](https://store.steampowered.com/app/1205520/) | 16세기 필사본 · 목판화. 인물은 정면 · 3/4 측면 도상이고, 인물마다 다른 서체로 대사가 쓰인다. 학자 자문을 받았다(표현 조사 §2.15) | 원전 미술의 제약(정면 도상)을 그대로 화면 문법으로 · **서체가 인물을 말한다** → 영웅별 카드 · 대사 서체(만신은 무가 필사체 등) | 중세 유럽 · 화면 대부분이 글 | UI · 카드 | 3 |
| **The Mooseman** — 2017-02-17 · Morteshka(러시아) · PC · 콘솔 · [Steam](https://store.steampowered.com/app/574310/) · [Morteshka](https://www.morteshka.com/) | 코미 · 핀우그르 신화. **페름 동물 양식(고대 청동 장식)** 으로 그린 세 층의 세계를 지나는데, 그중 아래 세상이 죽은 이들의 곳이다. 숨은 것을 보는 주인공의 짧은 횡스크롤 | **샤먼 신화 + 저승 여행 + 고대 공예 양식이 곧 화풍** — 우리와 구조가 가장 닮은 소품. 유물 양식을 그대로 화면에 세운 대담함 | 2시간 안팎의 소품 · 페름 양식 그대로 | 배경 · 원귀 | 4 |
| **The Banner Saga** — 2014-01-14 · Stoic · PC · 콘솔 · [Steam](https://store.steampowered.com/app/237990/) · [개발 블로그](https://bannersaga.com/?p=6726) · [Gaming Nexus](https://www.gamingnexus.com/FullNews/Disney-vs-The-Banner-Saga-(and-everybody-wins!)/Item31863.aspx) | 「잠자는 숲속의 공주」의 아이빈드 얼(Eyvind Earle) 양식을 따른 평면 배경 + 로토스코프 손 애니. "더 진지한 어른 이야기에 맞는 양식"이라 골랐다 | 이미 있는 고전 양식을 진지한 톤에 빌리는 법 · 행군 횡스크롤 장면의 쓸쓸함 → 저승길 이동 | 디즈니 고전 연상 · 전투는 격자 쿼터뷰라 우리와 다르다 | 배경 · 이동 장면 | 3 |

- **한국 원전**(§2.1): 감로탱(고혼이 의례를 거쳐 위로 인도되는 세로 구도) · 무신도(정면성 · 광물 안료) · 꼭두(목인 비례) · 민화.
- **소규모 제작**
  - 평면색 + 굵은 형태는 컷아웃 리그와 가장 잘 맞는다. 원귀 47을 같은 품질로 내기도 가장 쉽다 (판단).
  - 두 선 체계는 원귀마다 그림을 2~3벌(원한 · 풀림 · 해원) 요구할 수 있다. 선 굵기 · 떨림을 셰이더로 바꿀지 원화를 따로 그릴지 먼저 시험한다 (판단).
  - 판화 결은 실제 목판 · 고무판 찍기를 스캔해 텍스처로 쓴다.
- **흉내로 보일 위험**: 중. Cartoon Saloon은 고유 룩이 강하다 → **원리(두 선 · 평면 도상)만 빌리고**, 형태 · 문양은 한국 원전에서 가져온다. s1(민화) 판정의 "잔칫날처럼 밝다"는 문제는 「Song of the Sea」가 푼 문제다 — 채도를 누르고 밤 · 물 · 안개의 찬 색을 바탕에 깐다.

### C. 종이 · 한지 · 공예 재료 (「모노노케」 · 넋전식)

> 실제 종이 · 판지 · 오림의 재료감을 화면 전체에, 또는 원귀에만 입힌다. 손맛은 재료에서 온다.

| 작품 · 기본 | 생김 | 빌릴 것 | 피할 것 | 쓰임 | 적합 |
|---|---|---|---|---|---:|
| **「모노노케」 Mononoke** — 2007 TV 12화 · Toei Animation(나카무라 겐지 감독) · 극장판 「Phantom in the Rain」 2024(Twin Engine 제작 · EOTA 애니, Netflix) · [극장판 공식(일본어)](https://www.mononoke-anime.com/) · [Netflix](https://www.netflix.com/title/81580574) · [위키백과](https://en.wikipedia.org/wiki/Mononoke_(TV_series)) · [nippon.com](https://www.nippon.com/en/japan-topics/c030287/) | 실제 화지(和紙)를 화면 필터로 써서 화면 전체가 낡은 종이 위에 있는 듯하다. 우키요에처럼 평면적이고 또렷한 배경. 약장수는 모노노케의 **형(形) · 진(真) · 리(理)** 를 알아야 칼을 뽑는다 | **해원 조건 = 형 · 진 · 리** → 원귀 정보를 세 단계로 여는 UI · 실물 종이 스캔을 화면 필터로(가장 싼 "진짜 결") · 장식 테두리 | 우키요에 · 가부키 색과 문양은 일본 고유 룩 · 장식이 넘치면 카드 전투 정보를 가린다 | UI · 배경 · 해원 규칙 | **5** |
| **Paper Ghost Stories: Third Eye Open** — 2024-09-04 · Cellar Vault Games(말레이시아) · PC · 콘솔 · [Steam](https://store.steampowered.com/app/1983300/) | 말레이시아 교외에서 친구 · 가족 · 귀신과 이야기하는 성장담. 동남아 지전(紙錢) 공예에서 온 "종이 극장"(화풍 연구 §F12) | **망자의 종이가 곧 화풍**인 아시아 민속 공포의 선례 → 넋전 · 지전 · 지화 | 동남아 지전 문양 · 규모가 작아 시장 검증은 약하다 | 원귀 · 배경 | 4 |
| **「Kubo and the Two Strings」** — 2016 · Laika · 스톱모션 장편 · [위키백과](https://en.wikipedia.org/wiki/Kubo_and_the_Two_Strings) · [NPR](https://www.npr.org/2016/08/19/490398272/a-samurais-son-makes-stop-motion-magic-with-music-and-origami) | 수묵 · 종이접기 · 기리가미 · 노(能) · 우키요에의 영향. **샤미센 소리로 종이 인형이 살아난다** | 악기 소리로 종이가 움직인다 → **잽이 장단에 넋전이 반응**하는 연출 · 실물 재료에 닿는 빛 | 사무라이 · 노 가면 그대로 · 스톱모션은 우리 규모 밖 | VFX · 원귀 움직임 | 4 |
| **「尼山萨满 Nishan Shaman」** — 2018 · NEXT Studio(텐센트) · iOS 리듬 게임 · [App Store](https://apps.apple.com/app/id1386115658) · [TouchArcade](https://toucharcade.com/?p=238800) · [보도 자료](https://thegg.net/press-releases/the-chinese-folk-music-game-nishan-shaman-arrives-on-the-app-store-this-july/) | 만주족 「니샨 샤먼」 — 여성 샤먼이 부잣집 아들의 넋을 되살리는 이야기. 인물 · 무대를 **만주 종이오리기**로 그렸고, 두 입력 리듬 게임이다. 대학 졸업생 6명이 5개월에 만들었다 | **샤먼 + 넋 되찾기 + 민속 오림 + 리듬** — 주제가 가장 가까운 게임 · 작은 팀 규모 | 만주 · 중국 전지(剪纸) 문양 · 모바일 소품 · Steam 판 없음 | 원귀 · 장단 UI | 4 |
| **Phonopolis** — 2026-05-20 · Amanita Design(체코) · PC · [Steam](https://store.steampowered.com/app/1206070/) · [공식](https://www.amanita-design.net/games/phonopolis.html) · [Killscreen](https://www.killscreen.com/amanita-design-built-a-dystopian-city-out-of-real-cardboard-then-digitized-it/) | 세트를 모두 실제 판지로 만든 뒤 디지털 3D로 옮겼다. "판지로 만든 손칠 3D 세계"(Steam) | **실물을 만들고 스캔 · 촬영한다** — '진짜 손맛'의 가장 직접적인 해법이고, 코드 시안과 정반대다 | 3D 비용 · 선전 포스터풍 디스토피아 톤 | 배경 · 본진 | 3 |
| **Ghostwire: Tokyo** — 2022-03-24(Steam) · Tango Gameworks · PC · 콘솔 · [Steam](https://store.steampowered.com/app/1475810/) · [GamePressure 해설](https://www.gamepressure.com/ghostwire-tokyo/katashiro-and-absorbing-spirits/z3f92b) | 떠도는 넋 무리를 **가타시로(종이 인형)** 에 담아 공중전화로 보낸다 | **종이 인형 = 넋의 그릇**이 게임 규칙으로 바로 읽힌다 → 넋전 원귀 · 해원 뒤 넋전 거두기 | 도쿄 네온 · 신도 도상 | 원귀 · 해원 규칙 | 3 |

- 종이 덱빌더 선례(HELLCARD · Book of Demons)와 실물 모형 게임(Lumino City · Papetura)은 [화풍 연구](../../13-style-study.md) §F12에 있다.
- **소규모 제작**
  - 가장 싼 단계는 실제 한지 · 장지를 스캔해 화면 필터와 원귀 재질로 쓰는 것이다(「모노노케」식). 지금 슬라이스의 "코드로 흉내 낸 한지 결"을 바로 바꿀 수 있다 (판단).
  - 중간 단계: 넋전 원귀를 실제 한지로 오려 스캔한다. 가장자리가 펄럭이는 메시는 지금 리그 그대로 쓴다.
  - 비싼 단계: 실물 디오라마 · 판지 세트는 본진 · 정지 화면에만 쓴다.
- **흉내로 보일 위험**: 중. 종이 게임이 많아 종이만으로는 차별화가 안 된다(화풍 연구 G5) → 넋전 · 지화 · 지전이라는 **의례에서의 쓰임**이 차별점이다.

### D. 어두운 먹선 · 민속 공포 (Darkest Dungeon 계열)

> 짙은 검정 덩어리와 거친 선으로 공포를 낸다. 가독성은 가장 좋지만, 우리 화면 배치와 겹치는 대표작이 있다.

| 작품 · 기본 | 생김 | 빌릴 것 | 피할 것 | 쓰임 | 적합 |
|---|---|---|---|---|---:|
| **Darkest Dungeon · II** — 2016-01-19 · 2023-05-08 · Red Hook Studios · PC · 콘솔 · [Steam 1](https://store.steampowered.com/app/262060/) · [Steam 2](https://store.steampowered.com/app/1940340/) · [GameSpot 아트 인터뷰](https://www.gamespot.com/articles/the-gothic-sensibilities-of-darkest-dungeon/1100-6424880/) | 목판화 · 채식 필사본 느낌, 짙게 고인 검정, 거친 채색. "오래되고 닳은" 느낌과 "쓸쓸하고 신비로운" 분위기를 노렸다. 2편은 3D로 가면서도 검정과 거친 질감을 지켰다 | 인물이 겹쳐도 갈리는 **검정 실루엣 가독성** · 인물의 결함을 "잘 보이면서 매력 있게" · 측면 파티 화면의 표준 | **우리 화면 배치가 이미 DD와 같다**(측면 · 파티 대 적). 선까지 같으면 "한국판 DD"가 된다(s3 판정과 같은 위험) | 영웅 · 원귀 실루엣 | 3 |
| **Mundaun** — 2021-03-16 · Hidden Fields(1인 개발, 스위스) · PC · 콘솔 · [Steam](https://store.steampowered.com/app/720350/) · [PC Gamer](https://pcgamer.com/mundaun-a-hand-pencilled-tale-of-horror-in-the-swiss-alps-is-coming-in-march) | 인물 · 장면 · 환경 텍스처를 모두 손으로 연필 스케치한 회색조 알프스 민속 공포. 6년 반 걸렸고, 스위스 게임 어워드 시각 디자인상을 받았다 | **3D에서도 연필 텍스처로 손맛을 지킨** 극단적 사례 — 민속 공포가 "그림"으로 무서울 수 있다 | 흑백이라 정보 색이 없다 · 1인칭 · 한 사람이 6년 넘게 걸렸다 | 배경 · 원귀 질감 | 4 |
| **Detention 返校** — 2017-01-12 · Red Candle Games(대만) · PC · 콘솔 · [Steam](https://store.steampowered.com/app/555220/) · [공식](https://www.redcandlegames.com/) | 계엄기 대만 학교와 민간신앙. 측면 2D(화풍 연구 §F4) | **아시아 민속 공포를 측면 2D로** · 향 · 부적 · 지전 같은 의례 소품이 공포와 애도를 함께 낸다 | 대만 도교 · 불교 도상 · 정치 비극 소재 | 배경 · 원귀 소품 | 4 |
| **Firework 烟火** — 2021-02-03 · Shiying Studio(중국) · PC · [Steam](https://store.steampowered.com/app/1288310/) · [Gematsu](https://www.gematsu.com/games/firework) | 장례식에서 난 불로 다시 연 학살 사건. 중국 시골 마을이 무대이고, "향수 어린 수채화풍"에 음산한 분위기(Steam). 리뷰 약 4.1만 | **장례 · 제례 소품으로 애도와 공포를 한 화면에** · 수채풍 복고 색이 공포를 감싼다 | 중국 장례 도상 · 강력 사건 소재 | 배경 · 원귀 사연 | 4 |
| **Black Book** — 2021-08-10 · Morteshka · PC · 콘솔 · [Steam](https://store.steampowered.com/app/1138660/) · [Gematsu](https://www.gematsu.com/2021/07/black-book-launches-august-10) | 슬라브 민속. 죽은 연인을 되살리려는 젊은 마녀가 주인공인 **카드 기반 RPG**. 주문 카드를 모아 마귀와 싸운다. 면을 크게 나눈 저폴리곤 3D에 밤 파랑과 불빛 주황을 쓰고, 카드 면은 판화 같은 흑백 그림이다(2026-12-08 Steam 상점 화면으로 관찰) | **민속 + 카드 전투**를 함께 만든 선례 → 주문 카드 · 봉인 이미지 · 어두운 민속 UI | 마귀를 퇴치하는 톤이다(해원이 아님) | 카드 · UI | 3 |

- **소규모 제작**: 색이 적어(검정 + 강조색 하나) 빠르다. 다만 손그림 먹선은 그리는 사람마다 달라 품질 관리가 어렵다(s3 판정).
- **흉내로 보일 위험**: 높음. **빌릴 것은 원리 하나** — "검정 덩어리 실루엣 + 정보 색 하나"(s3 판정에서 "붉은색 하나가 곧 정보 색"이 가장 잘 읽혔다).

### E. 수묵담채 — 먹 번짐 · 여백 (Okami · Mirages of Winter식)

> 먹의 번짐과 여백으로 분위기를 만든다. 분위기는 가장 좋지만, 정보가 묻히고 한국성이 저절로 생기지 않는다.

| 작품 · 기본 | 생김 | 빌릴 것 | 피할 것 | 쓰임 | 적합 |
|---|---|---|---|---|---:|
| **Okami · Okami HD** — 2006 PS2 · Clover Studio / 2017-12-12 PC · Capcom · [Steam](https://store.steampowered.com/app/587620/) · [Engadget](https://www.engadget.com/2017-09-12-okami-remastered-december-12th.html) | 스미에 붓 · 먹 화풍의 셀 셰이딩. 붓으로 화면에 획을 그어 세상을 바꾼다 | **붓 획 = 행동** → 카드를 쓰는 순간 먹 획 VFX · 정화되면 꽃이 피는 연출(해원) · 종이 결 필터 | 아마테라스 · 신도 도상 · "수묵 = 일본"으로 읽힘 · 판매가 약했다(화풍 연구 §F10) | VFX · 배경 | 4 |
| **Mirages of Winter** — 2020 모바일 · 2022-11-22 Steam · Mirari Games(프랑스) · [Steam](https://store.steampowered.com/app/1937510/) · [Epic](https://store.epicgames.com/p/mirages-of-winter-604dc1) | "스미에 세계", 손으로 그린 수묵 섬, "도교와 선(禪)에서 영감"(Steam). 오행 퍼즐. 음악은 대금으로 작곡 · 연주했다(App Store · Epic 설명) | 손그림 수묵 풍경을 퍼즐 화면으로 쓴 소규모 사례 · 대금 소리 | **'한국 수묵'으로 알려졌지만 상점 설명은 도교 · 선이고, 한국과의 고리는 대금뿐이다** ⚠️ → 수묵만으로는 한국이 읽히지 않는다 | 배경 | 3 |
| **「山水情 Feeling from Mountain and Water」** — 1988 · 上海美术电影制片厂(상하이 미술영화제작소) · 수묵 단편 약 18~20분, 대사 없음 · [위키백과](https://en.wikipedia.org/wiki/Feeling_from_Mountain_and_Water) · [안시 1989 선정](https://www.annecyfestival.com/about/archives:en/1989:en/official-selection/film-index:film-890504) · [BFI](https://www.bfi.org.uk/sight-and-sound/features/te-wei-founding-father-chinese-animation) | 종이 위 물먹으로 그린 산수 속, 늙은 금(琴) 연주자와 제자의 이별. 이 스튜디오 수묵 애니의 마지막 작품이다 | **움직이는 먹 번짐과 여백으로 이별을 말한다** → 해원 순간 · 장 끝 막간 · 원귀가 흩어지는 VFX | 중국 문인화 산수 그대로 → 진경산수 · 실경으로 바꿔야 한다 · 정보 표시가 불가능하다 | 막간 · VFX · 배경 | 4 |
| **「中国奇谭 Yao-Chinese Folktales」** — 2023 · 上海美术电影制片厂 × bilibili · 8편 옴니버스(편당 약 20분) · 2시즌 2026-01(9편, 목판화 편 포함) · [China Daily](https://www.chinadaily.com.cn/a/202301/28/WS63d48c58a31057c47ebab7d6.html) · [Sixth Tone](https://www.sixthtone.com/news/1012030/new-chinese-animation-puts-modern-spin-on-traditional-stories) · [People's Daily(2시즌)](https://en.people.cn/n3/2026/0116/c90000-20415078.html) | 요괴(妖) 이야기 8편이 편마다 수묵 · 연필 · 종이오리기 · 인형 · CG로 기법을 바꾼다. 공개 2주에 6,500만 회 조회(학술 논문 인용 ⚠️) | **요괴를 불쌍하고 평범한 존재로 보는 시선** · 편마다 기법을 바꿔도 한 작품으로 묶인다 → 저승 구간마다 재료를 변주 | 중국 요괴 도상 | 원귀 · 지역 배경 | 4 |
| **Eastern Exorcist** — 2021-07-07 · Wildfire Game(중국) · PC · 콘솔 · [Steam](https://store.steampowered.com/app/1120810/) | 측면 2D 동양 퇴마 액션. 수묵풍 손그림 프레임 애니(화풍 연구 §F10). 리뷰 약 6.1천 | 측면 2D에서 수묵 인물 · 요괴가 움직이는 실제 예 → 먹 인물이 액션 중에 읽히는지 확인하는 용도 | 중국 퇴마 · 무협 이미지 | 원귀 움직임 | 3 |
| **「绘真·妙笔千山」** — 2018 발표 · 2019-01 iOS ⚠️(출처끼리 다름) · NetEase × 고궁박물원 · 모바일 · [17173(중국어)](https://news.17173.com/content/06052018/105438053.shtml) · [ifanr(중국어)](https://www.ifanr.com/app/1157155) | 북송 「천리강산도」의 청록산수를 그대로 게임 화면으로 옮겼다. 측면 평면 시점과 3D 시점을 섞어 그림 속으로 들어간다 | 먹이 단색일 때의 대안 — **석청 · 석록 광물 안료 팔레트**(무신도도 광물 안료다) · 그림 속으로 들어가는 구조 | 중국 국보 이미지 · 화사함 | 배경 팔레트 | 2 |
| **Total War: THREE KINGDOMS** — 2019-05-23 · Creative Assembly · PC · [Steam](https://store.steampowered.com/app/779340/) · [GamesBeat 아트 인터뷰](https://gamesbeat.com/how-creative-assembly-conceived-the-art-for-total-war-three-kingdoms/) | 2D 화면의 주제가 "흐르는 먹"이다(아트 디렉터 인터뷰). 화선지 바탕에 검은 먹이 번지고 그 위에 세부를 채워 인물 그림을 만든다. 대표 그림 · 개혁 나무(먹으로 그린 매화 가지) · 지도 테두리가 모두 먹 번짐이다(2026-12-10 Steam 화면으로 관찰). 전투 자체는 사실적인 3D다 | **먹을 "가미"하는 법** — 인물은 또렷하게 두고 테두리 · 배경 · 화면 전환에 먹 번짐을 쓴다 · 먹 + 붉은 색 한 점 · 진행 나무를 그림 한 장(가지와 꽃)으로 | 삼국지 도상 · 사실적 3D 전투는 해당 없음 | UI · 인물 그림의 먹 처리 | 4 |

- **소규모 제작**: 먹 번짐을 셰이더로 만들면 "코드 수묵"이 된다(s0 판정 "얌전한 수묵"). 실제 먹 번짐과 붓 획을 종이에 수십~수백 개 찍어 스캔한 라이브러리를 스탬프로 쓴다 (판단). 배경 · VFX에는 강하고 인물 · 의도 표시에는 약하다.
- **흉내로 보일 위험**: 높음. Okami와 중국 수묵 게임이 먼저 떠오른다. s3 판정의 "수묵 사무라이류 범동아시아"도 같은 위험이다. 한국 근거는 진경산수 · 민화 산수 · 무신도의 구름과 물결 도상이다.

### F. 애도의 부드러운 2D — 수채 · 손 애니 (Spiritfarer · GRIS식)

> 부드러운 선과 색의 회복으로 슬픔을 그린다. 톤은 가장 가깝지만, 전투 화면 근거가 약하고 프레임 애니 비용이 크다.

| 작품 · 기본 | 생김 | 빌릴 것 | 피할 것 | 쓰임 | 적합 |
|---|---|---|---|---|---:|
| **Spiritfarer** — 2020-08-18 · Thunder Lotus · PC · 콘솔 · [Steam](https://store.steampowered.com/app/972660/) · [Game Developer](https://gamedeveloper.com/design/inside-the-thoughtful-design-of-thunder-lotus-i-spiritfarer-i-) · [GameSpot](https://gamespot.com/articles/spiritfarer-creative-director-when-creating-art-you-have-to-be-vulnerable/1100-6494493/) | 넋을 배로 에버도어까지 배웅한다. 넋마다 다른 의인화 동물이고, 약 80%는 팀이 알던 실제 사람에게서 왔다. 눈에 편하고 쓸쓸한 향수가 도는 단순한 스타일 | **원귀는 한때 실제 누군가였다** → 생전 직업 · 버릇을 실루엣에 남긴다 · 배웅 · 포옹 연출을 해원 장면에 · 넋이 포옹을 거절할 수 있다 → 해원을 강요하지 않는 톤 | 동물 의인화 · 코지 톤 · 실제 고인을 본뜨는 일은 우리 쪽에서 윤리 검토가 필요하다 | 원귀 · 해원 | **5** |
| **GRIS** — 2018-12-13 · Nomada Studio · PC · 콘솔 · [Steam](https://store.steampowered.com/app/683320/) · [공식](https://nomadastudio.com/) | 슬픔의 단계를 색으로 보여 준다. 수채 손그림 배경과 프레임 손 애니(화풍 연구 §F14) | **색이 돌아오는 것 = 회복** → 해원한 원귀 · 구간에 색이 돌아오는 연출(넋등과 함께) | 전투가 없다 · 추상이라 원귀 47의 개성이 사라진다 | VFX · 지역 진행 | 4 |
| **Neva** — 2024-10-15 · Nomada Studio · PC · 콘솔 · [Steam](https://store.steampowered.com/app/2420660/) | 죽어 가는 세계에서 늑대와 함께하는 사랑과 상실 이야기. 회화 같은 화면에 전투가 있다 | 회화 화면에서도 전투가 된다는 예. 장면마다 한 가지 색이 화면을 채우고 어둠은 검은 실루엣으로 놓인다(2026-12-08 Steam 상점 화면으로 관찰). 전투 중 가독성은 정지 화면으로는 판단하지 못했다 ⚠️ | GRIS 계열 미니멀 | 원귀 오염 표현 | 3 |
| **Kena: Bridge of Spirits** — 2021 PS · 2022-09-26 Steam · Ember Lab · [Steam](https://store.steampowered.com/app/1954200/) · [80.lv 제작기](https://80.lv/articles/ember-lab-on-art-animation-behind-kena-bridge-of-spirits/) · [Epic 블로그(로트)](https://store.epicgames.com/news/why-a-cowboy-hat-the-adorable-rot-of-kena-bridge-of-spirits) | 넋 안내자가 상처나 미련 때문에 머문 넋을 풀어 보낸다. 애니메이션 스튜디오 출신의 영화풍 3D. 작은 정령 '로트'는 처음엔 개성 없는 덩어리였다가 모자 수십 종을 쓴 동료가 됐다. 웨비상 아트 디렉션 부문 수상 | **톤 쌍둥이** — 오염된 모습과 풀려난 모습의 대비 · 작은 넋 무리(쓰러진 영웅의 작은 넋, 해원 뒤 꽃잎) | 3D 영화풍 비용 · 픽사풍 귀여움 | 원귀 · 해원 | 4 |

- **소규모 제작**: 프레임 손 애니가 핵심이라 가장 비싸다(Spiritfarer는 Toon Boom 프레임 + 컷아웃, GRIS는 프레임). → 전면 화풍으로 쓰지 않고 **해원 순간 연출과 원귀 디자인 원칙**만 빌린다.
- **흉내로 보일 위험**: 중. "코지한 애도"로 미끄러지면 민속 공포가 빠진다.

### G. 페인터리 일러스트 2.5D (Hades식)

> 칠한 일러스트 인물과 손그림 배경. 장르의 주류라 안전하지만 묻힌다.

| 작품 · 기본 | 생김 | 빌릴 것 | 피할 것 | 쓰임 | 적합 |
|---|---|---|---|---|---:|
| **Hades · Hades II** — 2020 · 2025-09-25(1.0) · Supergiant Games · PC · 콘솔 · [Steam II](https://store.steampowered.com/app/1145350/) · [공식](https://www.supergiantgames.com/games/hades-ii/) · [1.0 공지](https://www.supergiantgames.com/blog/hades2-coming-sep25/) | 칠한 대화 초상 + 쿼터뷰 전투. 팀 20명 미만, 1편 초상 59 · 모델 68(화풍 연구 §6.2) | **초상의 매력** — 슬라이스 약점 "기호 수준의 얼굴"에 대한 처방 · 신화 인물을 현대적으로 다시 그리는 자신감 | 로그라이크라면 Hades 화풍부터 떠오른다 · 매끈한 미형은 애도와 부딪힌다 | 영웅 초상 · 대화 | 3 |
| **Child of Light** — 2014-04 · Ubisoft Montréal · PC · 콘솔 · [Steam](https://store.steampowered.com/app/256290/) · [위키백과](https://en.wikipedia.org/wiki/Child_of_Light) | UbiArt 엔진의 수채 동화책. 아마노 요시타카 · 지브리의 영향. **측면 턴제 파티 전투** | 측면 턴제 전투 + 손그림 수채가 실제로 된 예 — 우리 화면 구조와 같다 | 아마노 연상 · 동화 톤 | 배경 · 전투 무대 | 3 |
| **Hollow Knight · Silksong** — 2017-02-24 · 2025-09-04 · Team Cherry · PC · 콘솔 · [Steam](https://store.steampowered.com/app/367520/) · [Silksong](https://store.steampowered.com/app/1030300/) | 핵심 3인의 손그림 2D, 저채도 고딕 카툰(화풍 연구 §F6) | 적은 인원으로 일관된 손그림 세계 · 어두운 배경 위 밝은 실루엣 대비 | 벌레 카툰 · 귀여운 비율 | 배경 · 실루엣 | 2 |
| **Nine Sols** — 2024-05 · Red Candle Games · PC · 콘솔 · [Steam](https://store.steampowered.com/app/1809540/) | 도교 신화를 손그림 2D로(화풍 연구 §F4) | 동아시아 종교 도상을 고밀도 손그림으로 | SF · 도교 | 배경 | 2 |
| **Bō: Path of the Teal Lotus** — 2024-07-17(UTC) · Squid Shock Studios · PC · 콘솔 · [Steam](https://store.steampowered.com/app/1614440/) · [Gematsu](https://gematsu.com/2024/02/bo-path-of-the-teal-lotus-launches-july-18-for-ps5-xbox-series-switch-and-pc) | 일본 민속에서 온 화사한 손그림 2.5D 액션 | 요괴를 손그림으로 움직이는 예 | 일본 요괴 · 화사함 | 원귀 움직임 | 2 |

- **소규모 제작**: 초상과 전투 인물을 따로 만들어야 해서 비용이 두 배로 든다. Hades는 2D 포토샵에 3D 도구(Maya · ZBrush)까지 썼다.
- **흉내로 보일 위험**: 높음. 장르 주류라 "안전하지만 묻힌다"(화풍 연구 F4).

---

## 2. 방향을 가로지르는 레퍼런스

### 2.1 한국 무속 · 저승의 시각 언어 — 어느 방향이든 쓰는 고증 층

| 작품 · 기본 | 시각 언어 | 빌릴 것 | 피할 것 | 쓰임 | 적합 |
|---|---|---|---|---|---:|
| **「곡성」** — 2016 · 나홍진 감독 · 영화 · [씨네21 제작진 인터뷰](https://cine21.com/news/view/?mag_id=84128) | 무당 일광은 처음에 **파란 슈트**로 나온다(잘나가는 남성 무속인의 옷차림을 참고했다). 무복은 **삼베에 색을 입힌 거친 천** — 실크처럼 몸에 감기지 않는 뻣뻣함을 골랐다. '살 날리는 굿'은 실제로 드물어 창작했고, 죽은 동물과 장승 같은 말뚝으로 상징했다. 121회차 중 97회차가 로케이션 | **무복의 재질감**(삼베 · 거친 천 · 뻣뻣함) → 만신 · 작두박수 의상 · 현대 복식과 전통 복식의 대비 | 살 날리기 · 동물 희생 · "무당 = 저주 · 사기" 인상(매체 리뷰 §5) · 외지인 = 일본 악마 구도 | 영웅 의상 · 소품 | 3 |
| **「파묘」** — 2024 · 장재현 감독 · 영화 · [씨네21 연출 분석](https://cine21.com/news/view?mag_id=104581) · [씨네21 인터뷰](https://cine21.com/news/view?mag_id=104252) | 첫 장면의 무당은 **얼굴 한쪽만 빛을 받는다**(음양, 과학과 미신 사이). 전반의 원혼은 흐리고 부드러운 빛으로 "심령사진처럼" 찍었고("귀신은 찍는 게 아니라 찍히는 거더라"), 후반의 '험한 것'은 몸을 또렷이 보여 준다. CG를 줄이고 실물 소품 · 로케이션을 썼다. 대살굿은 카메라 4대로 찍어 잘게 편집했다 | **원귀 = 흐린 빛 · 심령사진 / 보스 = 또렷한 몸**의 2단 연출 · 경계에 선 무당의 반쪽 조명 · 전문가 팀 구성(파티의 근거) | 대살굿의 동물 희생 · 일본 요괴 보스 · 민족주의 서사 | 원귀 연출 · 보스 · 영웅 | 4 |
| **「신과함께」** — 웹툰 2010~2012 네이버 · 영화 2017 · 2018 · [네이버웹툰](https://comic.naver.com/webtoon/list?titleId=697685) | 시왕 재판 · 삼차사를 대중화했다. 웹툰은 단순한 만화체이고(판단), 영화는 7지옥을 CG 블록버스터로 그렸다 | 저승 설정의 대중 기준점 — **무엇을 피할지** 아는 데 쓴다 | 7지옥 CG · 재판 구조 · 삼차사 조합(매체 리뷰 §1) | 피할 기준 | 2 |
| **「쌍갑포차」** — 웹툰 2016~ 다음(현 카카오웹툰) · JTBC 드라마 2020 · [위키백과](https://ko.wikipedia.org/wiki/쌍갑포차) | 꿈속 포장마차에서 손님의 한을 푸는 옴니버스. 화풍은 (관찰 못 함) | **원귀 1명 = 사연 1편** 구조 → 원귀 카드 · 사연 컷의 분량 기준 | '그승' · 꿈 포차 장치 | 원귀 사연 | 3 |
| **「구미호뎐」** — tvN 2020(16부작) · 스튜디오드래곤 · 하우픽쳐스 · [위키백과](https://en.wikipedia.org/wiki/Tale_of_the_Nine_Tailed) · [VFX 제작기(MTN)](https://news.mtn.co.kr/news-detail/2020111114571283148) | 삼도천 · 도산지옥 같은 저승 장면을 최소 세트 + VFX로 만들었다 | 저승 지형을 화려한 현대 판타지 VFX로 그리면 어떻게 보이는지 — **반대 방향의 기준** | CG 판타지의 화려함 · 미형 구미호 | 피할 기준 | 2 |
| **「악귀」** — SBS 2023 · 김은희 극본 · 스튜디오S · BA엔터테인먼트 · [OSEN 제작발표](https://www.osen.co.kr/article/G1112130670) | 한국형 오컬트. 민속학과 민속 소품이 단서가 된다. 공간 답사만 수십 차례 했다. 시각 세부는 ⚠️ 확인 못 함 | 일상 공간에 스민 민속 공포 → 노드 이벤트 · 마을 배경 | 실제 범죄 · 자살 소재 | 배경 · 이벤트 | 3 |
| **KPop Demon Hunters** — 2025 · Sony Pictures Animation · Netflix · [Netflix](https://www.netflix.com/title/81498621) · [SCMP](https://www.scmp.com/lifestyle/arts/article/3321931/how-kpop-demon-hunters-took-inspiration-koreas-female-shamans-who-scare-away-spirits) · [코리아타임스](https://www.koreatimes.co.kr/lifestyle/20250704/from-tigers-to-grim-reapers-korean-folklore-easter-eggs-in-kpop-demon-hunters) | 헌터는 무당 전통("노래와 춤으로 잡귀를 물리침"), 사자 보이즈는 저승사자(검은 한복 · 갓)에서 왔다 | 무당 = 노래 · 춤이라는 해석이 세계에서 통했다 → 굿 = 합주(우리 파티)의 설득력 | **검은 한복 + 갓 저승사자는 이제 KPDH 이미지다** → 차사는 다른 형상으로 · 화려한 애니 3D · 아이돌 미형 | 피할 기준 · 차사 | 2 |

**한국 미술 · 출판 원전**

| 원전 | 무엇 | 빌릴 것 | 조심할 것 |
|---|---|---|---|
| **감로탱(감로도)** — [한국민족문화대백과 「감로탱」](https://encykorea.aks.ac.kr/Article/E0000742) · [관련 항목](https://encykorea.aks.ac.kr/Article/E0066058) | 조선 시대 영혼 천도 의식에 쓴 불화. 하단의 고혼 · 아귀가 중단의 시식(施食) 의례를 거쳐 상단의 불보살 세계로 인도된다 | **해원 = 아래에서 위로** 오르는 세로 구도 · 의례 장면과 혼령을 한 화면에 · 18세기 작품의 풍속 묘사(원귀의 생전 직업) | 불화도 신앙 대상이다 — 도상을 그대로 베끼지 않고 구도 문법만 빌린다(표현 조사 §5) |
| **국립민속박물관** — 「꼭두」 기증 특별전(동서아트센터 기증 약 250점, 상여 · 장례, 기간 ⚠️) · 「말馬들이 많네」(2025-12-16~2026-03-02, 1950년대 무신도 속 백마신장 등) · [서울시 미디어허브](https://mediahub.seoul.go.kr/archives/2013403) · [뉴시스](https://www.newsis.com/view/NISX20251225_0003454765) | 꼭두 · 상여 · 무신도 실물 | 영웅 = 꼭두 목인의 **실물 비례 · 채색 기준** · 신장 무신도의 정면성 | 무신도는 신체(神體)다 — 신령을 적으로 쓰지 않는다 |
| **봄봄출판사 「우리 설화 그림책」** — 『저승 차사 강림이』(17권, 2022) · 『허웅아기』(15권, 2019) · 『서천꽃밭 한락궁이』(6권, 2011, 이공본풀이) · 『오늘이』(2권) · 『각시손님』(18권, 2025) · [시리즈 목록(알라딘)](https://aladin.co.kr/shop/common/wseriesitem.aspx?SRID=15106) | 제주 본풀이 · 저승 설화를 어린이 그림책으로 옮긴 시리즈 | 저승 · 차사 · 서천꽃밭을 한국 일러스트가 지금 어떻게 그리는지 보는 기준 | 그림은 (관찰 못 함) ⚠️ — 미리보기로 화풍을 확인한다 · 일러스트 차용 금지 |
| 웅진씽크빅 『바리공주』 — '두껍아 두껍아 옛날옛적에' 18권, 2011 | 바리데기 그림책 | 바리데기를 그린 그림책 기준 | 링크 · 그림 확인 못 함 ⚠️ |
| **서울미디어시티비엔날레 2025** — [The Art Newspaper](https://www.theartnewspaper.com/2025/08/27/seoul-mediacity-biennale-searches-for-the-mystical-in-contemporary-art) · [코리아타임스](https://www.koreatimes.co.kr/amp/lifestyle/arts-theater/20251008/citywide-seance-seoul-mediacity-biennale-2025-calls-forth-spirits-and-stories) | 영성 · 죽음 · 신비를 다룬 동시대 미술("도시 전체의 굿판") | 동시대 미술이 무속을 다루는 방식 | 무신도를 재해석한 2025~26 전시는 찾지 못했다 ⚠️ |

### 2.2 K-민속 게임 지형 (2025~2027) — 화면 쪽은 비어 있다

자세한 무속 게임 리뷰는 [매체 리뷰](../lore/media-references.md) §3에 있다. 아래는 그 뒤에 나왔거나 발표된 작품이다. 화풍은 상점 태그 · 설명을 기준으로 적었다 ⚠️.

| 게임 | 만든 곳 · 시기 | 장르 | 화면 · 비고 |
|---|---|---|---|
| Mangui | Damulchi · 2025-04-18 | 턴제 로그라이크 | 도트. [Steam](https://store.steampowered.com/app/3220010/) |
| Mudang | Berrybell Games · 2026-09-08 | 무속 서바이버류 | 2D · 탑다운 · 픽셀 태그. 원귀는 "흰 상복의 원귀" 36종. **일부 아트 · 상점 에셋에 생성형 AI를 썼다고 고지**했다. [Steam](https://store.steampowered.com/app/5091930/) |
| Dokaebi Gate | NonSugar · 2026-10-05 앞서 해보기 | 생존 액션 로그라이트 | 안개 속 푸른 빛을 따라간 마을 사람 19명, 저승의 첫 재판 전에 동생을 데려온다. [Steam](https://store.steampowered.com/app/4982890/) |
| Seolhwa Dungeon | Sungkisoft · 2027-02 예정 | 턴제 로그라이크 | "저승사자가 세 턴 보면 이름을 부른다" — 설화의 규칙이 곧 적 행동이다. [Steam](https://store.steampowered.com/app/5544070/) |
| Ghosts Cast No Shadow | NEON GLITCH GAMES · 2026-11-12 | 코지 추리 | 조선 성문지기가 사람으로 둔갑한 요괴를 가린다. [Steam](https://store.steampowered.com/app/5515340/) |
| The Last Homecoming | hAi Corp · 2027-03 예정 | 탑다운 공포 | 한국 민간신앙 · 등불 탐색. [Steam](https://store.steampowered.com/app/5439520/) |
| The Shaman: What's in Your House? | Myosi · 2027 예정 | 무당 퇴마 어드벤처 | [Steam](https://store.steampowered.com/app/4634970/) |

→ **손으로 만든 결과 애도 톤을 앞세운 K-민속 게임은 없다**(R3). 대부분 픽셀 · 탑다운 액션 · 추리다.

### 2.3 원귀 디자인 — 괴물이 아니라 불쌍한 넋

| 레퍼런스 · 기본 | 어떻게 불쌍하게 보이나 | 「저승굿」에 옮기면 (판단) | 피할 것 | 적합 |
|---|---|---|---|---:|
| **가오나시** — 「센과 치히로의 행방불명」 2001 · Studio Ghibli · [지브리 공식](https://www.ghibli.jp/works/chihiro/) · [Slashfilm](https://www.slashfilm.com/1883300/no-face-spirited-away-explained) | 이름이 곧 '얼굴 없음'이다. 가면 하나와 검은 몸의 단순한 실루엣. 남의 목소리를 삼켜 말하고, 탐욕이 커질수록 몸이 부푼다. 흔히 외로움 · 인정 욕구로 읽힌다(감독의 설명은 짧고 열려 있다 ⚠️) | **한의 크기 = 몸의 크기** — 귀기가 쌓이면 부풀고, 해원 조건이 채워지면 작아진다. 원귀의 얼굴은 탈 · 넋전 얼굴 하나로 | 가오나시 실루엣(가면 + 검은 망토) 그 자체 | 5 |
| **Spiritfarer의 넋** — §1 F | 넋마다 실제 사람에게서 온 개성. 떠나보낼 때까지 함께 산다 | 원귀마다 생전의 직업 · 물건 하나를 실루엣에(뱃사공 = 삿갓 · 노) | 동물 의인화 | 5 |
| **Kena의 넋 · 로트** — §1 F | 미련 · 상처로 머문 넋. 오염 → 풀림의 대비 | 오염(구겨짐 · 먹물)과 풀림(펴짐 · 흰빛) — 슬라이스의 해원 · 처치 문법과 같다 | 픽사풍 | 4 |
| **「蟲師 Mushishi」** — 2005 · Artland · TV 애니 · [위키백과](https://en.wikipedia.org/wiki/Mushishi) | 벌레(蟲)는 "악이 아니라 살아남으려는 것"이다. 해결사가 진단하고 푼다. 도쿄 애니메 어워드 미술상 | 원귀는 악이 아니라 **사정이 있는 현상** · 차분한 자연 배경 | 일본 산촌 | 4 |
| **마카** — 「Song of the Sea」 §1 B | 슬픔을 견디지 못해 감정을 병에 봉인한 마녀. 악역이 아니라 상처 입은 어머니다 | 보스 원귀 = 남의 한까지 떠안은 존재 · 병 · 항아리 같은 봉인물 | 켈트 | 5 |
| **형 · 진 · 리** — 「모노노케」 §1 C | 원령의 형상 · 진실 · 이유를 알아야 벨 수 있다 | 해원 조건을 세 단계로 여는 UI | 우키요에 | 5 |
| **「犬王 Inu-Oh」** — 2021 베네치아 · 2022 일본 개봉 · Science SARU(유아사 마사아키 감독) · [위키백과](https://en.wikipedia.org/wiki/Inu-Oh) · [베네치아](https://www.labiennale.org/en/cinema/2021/orizzonti/inu-oh) | 헤이케 원령들의 이야기가 비파 법사와 춤꾼의 공연이 된다. 비파 낭송은 원래 죽은 이를 애도하고 달래는 일이었다 | **원귀의 사연을 공연(굿)으로 들려주는 것 = 해원** → 잽이 · 탈꾼의 연희가 원귀 사연을 재현하는 연출 | 록 공연 과장 · 노(能) 도상 | 5 |
| **Ghostwire의 넋** — §1 C | 떠도는 넋 무리를 종이 인형에 담아 보낸다 | 넋전에 담는다 | 도쿄 | 3 |

**공통 원칙 (판단)**
- 얼굴은 상징 하나(탈 · 넋전 얼굴)로 두고, 몸은 한의 양만큼 키운다.
- 공격 자세보다 **결여**(빈손 · 젖은 옷 · 끊긴 줄)로 사연을 말한다. s4 판정의 "빈손을 내밀어 삯을 청하는 뱃사공"이 이미 좋은 방향이다.
- 원귀마다 해원 전후 **두 상태**를 반드시 디자인한다.

### 2.4 덱빌더 카드 · UI — 카드 화면에서 무엇이 읽히나

| 게임 · 기본 | 카드 · 화면에서 본 것 | 빌릴 것 | 피할 것 | 적합 |
|---|---|---|---|---:|
| **Slay the Spire 2** — 2026-03-05 앞서 해보기 · Mega Crit · [Steam](https://store.steampowered.com/app/2868840/) · [PCGamesN 아트 방향](https://www.pcgamesn.com/slay-the-spire-2/art-direction) | 아트 디렉터 · 전담 애니메이터가 합류했다. 방향은 "더 선명하고 덜 회화적", VFX를 많이, "조금 으스스하지만 재미있게" | 카드 삽화는 장면보다 단순하고 선명하게 | 장르 표준 틀 그대로 | 3 |
| **Monster Train 2** — 2025-05-21 · Shiny Shoe · [Steam](https://store.steampowered.com/app/2742830/) · [Gaming Trend](https://gamingtrend.com/reviews/monster-train-2-review-a-monstrous-leap-forward-for-turn-based-deck-builders) | 1편보다 밝고 양식화했다. 혼잡한 순간의 가독성이 나아졌다는 평과 덜 매력적이라는 평이 갈린다 | 양식화로 가독성을 산다 | 색이 튀어 붐빈다 | 2 |
| **Wildfrost** — 2023-04-12 · Deadpan Games · Gaziter · [Steam](https://store.steampowered.com/app/1811990/) | 카툰 — "쇼를 훔친다"(표현 조사 §2.12) | 카드 위 캐릭터의 연기 | 귀여움 | 2 |
| **Cobalt Core** — 2023 · Rocket Rat Games · [Steam](https://store.steampowered.com/app/2179850/) | 픽셀 해상도 때문에 아이콘 · 글자를 줄일 수 없어 화면이 붐비지 않았다(표현 조사 §2.4) | **제약이 가독성을 지킨다** — 카드 숫자는 한 자리, 빈자리를 미리 둔다 | 픽셀 | 3 |
| **Balatro** — 2024-02-20 · LocalThunk(1인 개발) · [Steam](https://store.steampowered.com/app/2379780/) | 픽셀 + 셰이더 하나로 화면 전체의 손맛을 냈다 | 배경 셰이더 하나 — 한지 · 먹의 흐름 | CRT · 카지노 | 2 |
| **Griftlands** — 2021-06-01 · Klei · [Steam](https://store.steampowered.com/app/601840/) | "손으로 그린 환경", 측면 카드 전투. 인물의 몸짓 · 표정이 대사를 받친다 | 측면 카드 전투에서의 인물 연기 | Klei 프레임 애니 비용 | 3 |
| **Fights in Tight Spaces** — 2021-12-02 · Ground Shatter · [Steam](https://store.steampowered.com/app/1265820/) · [PC Gamer](https://www.pcgamer.com/fights-in-tight-spaces-is-a-stylish-turn-based-brawler-due-later-this-year) | 실루엣 미니멀 3D(SUPERHOT과 비교된다), 카드 + 액션 영화 연출 | 극단적 단순화가 카드 전투 정보를 살린다 | 차가운 첩보 톤 | 2 |
| **Inscryption** — 2021-10-19 · Daniel Mullins Games · [Steam](https://store.steampowered.com/app/1092790/) | 오두막 탁자 1인칭 카드 공포. 3D · 픽셀 · 실사 혼합 | **카드 = 낡은 물건** → 부적 · 지전 · 무가 필사본 재질의 카드 | 1인칭 탁자(파티가 몸으로 서지 않는다) | 3 |
| Black Book — §1 D | 민속 카드 RPG | 주문 카드 · 봉인 이미지 | 퇴치 톤 | 3 |

→ (판단) **배경에 손맛을 싣고, 인물 실루엣 · 의도 · 카드 숫자는 평면으로 둔다.** 카드 틀의 재질(한지 · 부적 · 지전)이 화풍의 손맛을 가장 싸게 전한다.

### 2.5 일본 · 중국 신화 게임 — "피할 거리"를 재는 기준

| 게임 · 기본 | 본 것 | 우리와의 거리 |
|---|---|---|
| **Nioh 3** — 2026-02-05(Steam 표기, 공식 2-06 — 시차) · Team Ninja · 코에이테크모 · [Steam](https://store.steampowered.com/app/3681010/) · [Gematsu](https://www.gematsu.com/2025/09/nioh-3-launches-february-6-2026) | 요괴가 들끓는 전국시대, 사실풍 3D 소울라이크 | 요괴 = 퇴치할 괴물 — 정반대 톤 |
| **Muramasa: The Demon Blade** — 2009 Wii · Vanillaware · 리마스터 「Revenant Blades」 2027 Steam 예정(화풍 연구) · [위키백과](https://en.wikipedia.org/wiki/Muramasa:_The_Demon_Blade) | 일본 회화풍 고밀도 측면 2D | 측면 2D 회화의 밀도와 움직임 기준. 일본 회화 그대로는 피한다 |
| **Kunitsu-Gami: Path of the Goddess** — 2024-07-18(Steam) · 7-19(다른 플랫폼) · Capcom · [Steam](https://store.steampowered.com/app/2510710/) · [Gematsu](https://gematsu.com/2024/06/kunitsu-gami-path-of-the-goddess-adds-ps4-and-xbox-one-versions-launches-july-19) | 무녀를 지키며 **가구라(神楽) 춤**으로 오염을 정화하는 액션 전략 | **의례 춤 = 행동 = 정화**라는 가장 가까운 콘셉트. 탈꾼 · 만신 연출은 신도 가구라 · 무녀 도상과 반드시 갈라야 한다 |
| **Black Myth: Wukong** — 2024-08 · Game Science · [Steam](https://store.steampowered.com/app/2358720/) | UE5 사실풍 중국 신화. 팀 13명 → 약 140명(화풍 연구) | 공포는 강하지만 비용 · 가독성 문제가 있고, 원귀가 괴물 쪽으로 밀린다(s8 판정) |
| **出将入相** — 2025-11-06 · 克里斯工作室 · [Steam](https://store.steampowered.com/app/3575930/) | 경극에서 영감을 받은 전략 로그라이크. 화풍은 (관찰 못 함) ⚠️ | 경극 · 희곡풍 게임에서는 뚜렷한 대표작을 찾지 못했다 |
| **Shadow Puppets & Beijing opera** — 2020-04-08 · 好几万个脑洞 · [Steam](https://store.steampowered.com/app/1240840/) | 피영(그림자극) 인물과 경극 음악으로 만든 15분 감상작 | 그림자극 · 연희를 짧은 막간으로 쓰는 예 |

중국 수묵 · 종이 쪽(「山水情」 · 「中国奇谭」 · Eastern Exorcist · 「绘真·妙笔千山」 · Nishan Shaman)은 §1 E · C에 있다.

### 2.6 요청 목록에 있었지만 덜 맞는 것

| 작품 | 까닭 |
|---|---|
| Sea of Stars — 2023-08 · Sabotage Studio · [Steam](https://store.steampowered.com/app/1244090/) | 픽셀에 조명을 얹은 밝은 모험 JRPG(관찰). 톤이 밝고, 픽셀은 덱빌더에서 가장 붐비는 화풍이다(화풍 연구 G2) |
| Cult of the Lamb — 2022-08-11 · Massive Monster · [Steam](https://store.steampowered.com/app/1313140/) | "귀여움 × 잔혹" 대비를 노렸다. 우리 톤은 "슬픔 × 아름다움"이다(화풍 연구 §4.4) |
| Black Myth: Wukong · Nioh 3 | §2.5 — 사실풍 3D, 요괴 퇴치 |
| Balatro · Wildfrost | §2.4 — 카드 화면 원리만 빌린다 |

---

## 3. 가장 추천할 방향 3개

### ① A. 한국 손그림 — 연필선 + 담채 (전면 화풍)

- **톤**: 「무녀도」가 무당 · 굿 · 비극을 이미 이 언어로 그렸다. 애도와 민속이 한 화면에 있다. 연필선의 떨림은 넋의 불안정함과 맞고, 해원 순간에 선이 풀리는 연출이 자연스럽다(「가구야 공주」의 감정 따라 변하는 선).
- **카드 전투 가독성**: 옅은 담채 바탕 위의 연필 · 먹 윤곽은 형태가 또렷하다. 정보 색(의도 · 피해)은 바탕에 없는 순색 하나로 두면 바로 튄다 (판단). 단 연필선은 축소에 약하다 → 카드 · 이름판 글씨와 숫자는 평면으로 따로 둔다(R5).
- **물린 까닭을 정면으로 푼다**: 시안은 "진짜 손 결이 없다"는 이유로 물렸다. 이 방향에서는 손 결이 곧 화풍이다(R1). Slay the Princess가 연필 원화 → 게임 에셋 공정을 증명했다.
- **차별화**: 한국 무속을 연필 손그림으로 그린 게임은 없다(R3).
- **위험**: 지브리 · 일본 서정으로 읽힐 수 있다 → 무복 재질(「곡성」의 삼베) · 무구 · 한지 결로 한국을 붙든다. 종이 공정은 느리다 → 프레임 애니는 해원 순간에만 쓴다.

### ② B. 민속 도상 양식화 — 두 선 체계 (형태 문법)

- **톤**: 「Song of the Sea」는 평면 도상으로도 애도가 된다는 것을 보여 준다. s1(민화)이 "잔칫날처럼 밝았던" 문제를 채도를 누르고 밤 · 물 · 안개 색을 바탕에 까는 방식으로 푼 선례다.
- **카드 전투 가독성**: 7개 방향 중 가장 높다. 평면색 + 굵은 형태는 겹친 파티 셋 · 원귀 넷도 가른다(Apotheon · Pentiment의 논리, 화풍 연구 G4).
- **규칙과 바로 이어진다**: 두 선 체계(R6) — 영웅(이승 · 꼭두 칼선)과 원귀(저승 · 넋전 번짐선). 해원이 진행될수록 원귀의 선이 날카로운 원한선에서 부드러운 선으로 바뀌면 **상태 표시가 화풍 안에 들어간다.**
- **위험**: Cartoon Saloon 고유 룩 → 원리만 빌리고, 형태는 한국 원전에서 가져온다(감로탱의 아래 → 위 구도, 무신도의 정면성, 꼭두의 비례).
- **A와 합친다**: 선은 연필 · 먹(A), 형태 문법은 평면 도상(B).

### ③ C. 종이 · 한지 재료 층 (A · B 위에 얹는 층)

- **톤**: 넋전 · 지전 · 지화는 의례의 종이다 — 재료가 곧 주제다. 「모노노케」는 실제 화지를 화면 필터로 써서 공포와 기품을 함께 냈다. Paper Ghost Stories는 망자의 종이가 아시아 민속 공포의 화풍이 될 수 있음을 보여 준다.
- **카드 전투 가독성**: 종이 필터는 화면 전체에 얇게 깔리고 정보는 그 위에 선다 → 가독성을 해치지 않는다. 단 「모노노케」식 장식 과밀은 금지한다.
- **규칙 연출**: 형 · 진 · 리 → 해원 조건을 세 단계로 여는 UI. Kubo → 잽이 장단에 반응하는 넋전. Ghostwire → 넋을 담는 종이 인형.
- **소규모 제작**: 실제 한지 스캔 필터는 가장 싼 "진짜 결"이다. 지금 슬라이스의 코드 한지 결을 바로 바꿀 수 있다.
- **위험**: 종이 게임이 많다 → 의례에서의 쓰임으로 차별화한다.

### 나머지 넷을 1~3위에 두지 않은 까닭

| 방향 | 까닭 | 빌릴 것 하나 |
|---|---|---|
| D 어두운 먹선 | 톤 5 · 가독성 5지만, **우리 측면 파티 배치가 DD와 같아 흉내 위험이 가장 크다** | 검정 실루엣 + 정보 색 하나 |
| E 수묵담채 | 가독성 2 · 범동아시아 위험(R4) | 먼 배경 · 장 끝 막간 · 원귀가 흩어지는 VFX |
| F 애도의 부드러운 2D | 프레임 애니 비용이 크고, 전투 화면의 근거가 약하다 | 해원 순간 연출 · 원귀 디자인 원칙(§2.3) |
| G 페인터리 2.5D | 장르 주류라 묻힌다 | 대화 초상의 매력(기호 얼굴의 처방) |

---

## 4. 이 목록을 쓰는 법 (제안)

1. **디자이너가 링크를 직접 연다.** 방향마다 "이 결은 좋다 / 아니다"를 표시한다. 특히 「무녀도」 예고편, Wolfwalkers · Song of the Sea 공식 페이지, 「모노노케」 극장판 페이지, Mundaun · Slay the Princess 상점 페이지.
2. **실물 재료 시험(A · B · C 공통).** 영웅 하나(만신)와 원귀 하나(뱃사공)를 실제 종이에 연필 · 먹으로 그려 스캔한다. 실제 한지 스캔 필터 한 장과 함께 지금 슬라이스 리그에 붙여, 1280×800에서 [화풍 연구](../../13-style-study.md) §4.5의 V1~V6을 본다. 코드 시안과 나란히 놓고 "손 결"이 생겼는지 판정한다.
3. **디자이너에게 물을 것**
   - (a) 톤의 눈금: 「무녀도」의 서정과 「파묘」의 공포 사이 어디인가.
   - (b) 영웅과 원귀의 선을 다르게 할 것인가(두 선 체계).
   - (c) 종이에 그리고 스캔하는 인력이 팀에 있는가. 없으면 외주 범위를 어디까지로 할 것인가.

---

## 5. 출처

각 표 행의 링크가 그 행의 출처다. 표에 없는 확인용 출처만 따로 적는다.

| 주제 | 출처 |
|---|---|
| 게임 개발사 · 출시일 · 리뷰 수 | Steam 상점 API `appdetails` · `storesearch`(2026-12-07 조회) |
| 「무녀도」 연도 · 수상 | [주간경향](https://weekly.khan.co.kr/article/202111221340251)(2018 부산 첫 공개 · 2020 안시 · 2021-11-24 개봉) · [안시 2020 수상 기록](https://www.annecyfestival.com/about/archives/2020/award-winners/film-index:film-20203143) · [HanCinema](https://www.hancinema.net/korean-director-wins-jury-award-at-annecy-animation-film-fest-142595.html) |
| 연필로 명상하기 작품 연표 | [씨네21(2017)](https://cine21.com/news/view/?mag_id=87922) · [머니투데이(2024, 「아가미」 안시 경쟁)](https://www.mt.co.kr/culture/2024/05/03/2024050213445763943) |
| 「가구야 공주」 제작비 · 화풍 | [위키백과](https://en.wikipedia.org/wiki/The_Tale_of_the_Princess_Kaguya_(film)) · [RogerEbert](https://www.rogerebert.com/reviews/the-tale-of-princess-kaguya-2014) |
| 「모노노케」 화지 텍스처 · 형진리 | [위키백과](https://en.wikipedia.org/wiki/Mononoke_(TV_series)) · [nippon.com](https://www.nippon.com/en/japan-topics/c030287/) · [Anime News Network(극장판)](https://www.animenewsnetwork.com/news/2024-09-26/netflix-to-stream-1st-mononoke-film/.216044) |
| Wolfwalkers 두 선 체계 | [CGW](https://www.cgw.com/Publications/CGW/2021/Jan-Feb-March-2021/Between-Two-Worlds.aspx) · [Cartoon Brew](https://www.cartoonbrew.com/feature-film/director-tomm-moore-reveals-new-details-about-wolfwalkers-coming-to-apple-tv-annecy-wip-193335.html) |
| Mirages of Winter의 한국 고리 | [Steam](https://store.steampowered.com/app/1937510/)(도교 · 선, 한국 언급 없음) · [Epic](https://store.epicgames.com/p/mirages-of-winter-604dc1) · [App Store](https://apps.apple.com/app/id1495221560)(대금) |
| 「中国奇谭」 기법 · 조회 수 | [XJTLU](https://www.xjtlu.edu.cn/en/news/2023/09/emotional-storytelling-and-modernised-folktales-power-a-new-era-of-chinese-animation) · [SAGE 논문](https://journals.sagepub.com/doi/full/10.1177/17468477241236129) |
| Nishan Shaman 팀 규모 | [Gaming Audio News](https://gamingaudionews.com/2018/07/16/chinese-folk-music-rhythm-game-nishan-shaman-coming-to-the-app-store/) |
| Spiritfarer 넋 디자인 | [Red Bull 인터뷰](https://www.redbull.com/us-en/spiritfarer-developer-thunder-lotus-games-interview) · [Toon Boom](https://www.toonboom.com/?p=10981) |
| Kena 아트 | [Unreal 인터뷰](https://www.unrealengine.com/developer-interviews/the-magic-of-creating-kena-bridge-of-spirits) · [Webby](https://winners.webbyawards.com/2022/games/general-games/adventure/204125/kena-bridge-of-spirits) |
| Child of Light 아트 | [Game Developer(GDC 영상)](https://gamedeveloper.com/art/video-discovering-the-art-direction-for-i-child-of-light-i-) · [Game Informer](https://gameinformer.com/games/child_of_light/b/xboxone/archive/2014/04/07/yoshitaka-amona-creates-unique-artwork-in-video-collaboration-child-of-light) |
| Neva 출시 | [Nintendo Life](https://www.nintendolife.com/news/2024/08/gorgeous-action-platformer-neva-delivers-release-date) |
| Phonopolis 출시 | [Gematsu](https://www.gematsu.com/2026/04/phonopolis-launches-may-20) |
| Inu-Oh 줄거리 · 비파 | [Hyperallergic](https://hyperallergic.com/752844/inu-oh-infuses-a-classical-japanese-tale-with-rock-n-roll/) |
| Kubo 영향 | [Vice Creators Project](https://thecreatorsproject.vice.com/blog/kubo-two-strings-japanese-printmaker-influenced-laika) |
| 「오늘이」 그림책(봄봄) | [알라딘 상품](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=401817059) · [『저승 차사 강림이』](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=287804346) |

### 5.1 확인 못 한 것

- **그림을 직접 보지 않았다.** 「생김」 칸은 모두 출처 글 · 공식 설명의 요약이다. 이미지는 내려받지 않았다(원칙).
- 「무녀도」 연도: 2018은 부산국제영화제 첫 공개, 2020은 안시 수상, 2021-11-24는 국내 개봉으로 정리된다(주간경향). 상영 시간(85분)은 검색 요약에서만 봤다 ⚠️.
- 「소나기」 개봉 연도(2017 ⚠️ — 2017 씨네21 기사는 "올해 개봉"이라 하고 같은 페이지 옆 칸은 2016으로 적었다).
- 「쌍갑포차」 · 「악귀」 · 그림책 시리즈 · 出将入相의 화풍 — (관찰 못 함). 「오늘이」 · Black Book은 2026-12-08에 그림으로 확인했다.
- Mirages of Winter를 '한국 수묵'이라 부를 근거 — 상점 설명에는 없다. 대금은 App Store · Epic 설명에만 있다.
- 「绘真·妙笔千山」 출시일(2018 발표 · 2019-01 iOS — 출처끼리 다르다).
- 「中国奇谭」 2주 6,500만 회는 학술 논문 인용으로만 확인했다.
- 가오나시에 대한 감독의 공식 설명 — 짧고, 2차 보도로만 확인했다.
- Neva의 전투 화면 가독성 — 정지 화면만 봤다. 움직임 속 가독성은 관찰 못 함.
- 국립민속박물관 「꼭두」 기증전의 정확한 기간.
- 웅진씽크빅 『바리공주』의 상품 링크.
- K-민속 게임(§2.2)의 화풍 — 상점 태그 · 설명 기준이다.
- 날짜 차이: Kunitsu-Gami(Steam 7-18 · 다른 플랫폼 7-19), Nioh 3(Steam 2-05 · 공식 2-06), Bō(UTC 7-17 · 발표 7-18), Hades II 1.0(공식 9-25 · 일부 보도 9-26) — 모두 시차 또는 보도 오류로 본다.

---

## 6. 변경 기록

| 날짜 | 변경 |
|---|---|
| 2026-12-07 | v0.1: 방향 7(A~G) · 방향별 레퍼런스 36 · 가로지르는 레퍼런스(한국 고증 층 · K-민속 게임 지형 · 원귀 디자인 · 덱빌더 카드 · 일본 · 중국 기준점) · 추천 3(A 연필선 + 담채 · B 두 선 체계 · C 한지 재료 층) |
