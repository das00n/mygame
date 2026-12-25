# AI 그림 서비스 — 캐릭터 디자인 · 작화 (2026-12-11 조사)

> 계기: 디자이너 결정 「사람작가는 더이상 제안하지 않는다. 요새 모든 그림과 드라마까지 ai로 만드는데 케릭터 디자인이나 작화에 특화된 서비스를 찾아줘」(2026-12-11).
> 그래서 출시 그림 정책은 [14 §6.3](14-graphics-pipeline-research.md)의 P1(사람 그림만)에서 **P3(AI 그림 + 고르고 손보기)** 쪽으로 바뀐다.
> 출처는 표의 링크다. 업체 자료와 2차 기사가 많다. 가격과 약관은 가입하기 전에 공식 페이지에서 다시 확인한다.
> 관계: [화풍 결정](15-style-references.md) §3 · [화면 디자인 캔버스](https://claude.ai/artifact/PiAZVuVQjmzx3HiemByy42)

---

## 0. 정한 분담 (디자이너 결정 2026-12-11)

> **2026-12-25 바뀜**(디자이너): 「디자인 작업에서 나노바나나 사용 여부는 상황에 따라서 판단하고 진행해줘」 — 아래 표의 디자인 도구는 기본값이지 고정이 아니다. Claude가 일마다 고르고 까닭을 말한다. 서비스별 쓰임은 [17 §5](17-character-presentation.md).

| 일 | 도구 | 비고 |
|---|---|---|
| **디자인** — 캐릭터 · 원귀 · 배경 · 카드 삽화 · 대표 그림 | **Nano Banana 3** | 시안은 Gemini 앱(구독 포함), 마무리(4K · 투명 배경 · 레이어 나누기)는 AI Studio(선불 크레딧 · 구독자 월 크레딧) |
| **게임 안 움직임** — 대기 · 공격 · 피격 · 강신 | Nano Banana 3의 레이어 나누기 → **Keyframe.it**(Spine 4.2 · PixiJS v8) | 영상이 아니라 부위 리그. 종이 오림 화풍은 그림자극처럼 관절로 움직이는 방식과 잘 맞는다 |
| **영상** — 상점 트레일러 · 홍보 영상 · 몇 초짜리 컷신(오프닝 · 엔딩 · 해원) | **Higgsfield** | Nano Banana 그림을 첫 장면으로 넣어 움직인다 |
| 화면 배치 · 인터페이스 · 지시문 · 기록 · 게임에 넣기 | Claude | |

- **Claude가 직접 부른다**(2026-12-11부터): 이 작업 환경에 Gemini API 키가 있어 Claude가 Nano Banana 3를 직접 부른다. 지시문은 레포 파일에 두고(화면 시안: `tools/art/screens/screens.json`), `python3 tools/art/screens/render.py`로 뽑으면 모델 · 지시문 · 설정 · 날짜가 `docs/design/ai-lab/screens/manifest.json`에 자동으로 남는다. 디자이너는 무엇을 뽑을지만 말한다. 비용은 AI Studio 선불 크레딧에서 나간다.
- 같은 인물 유지: 인물마다 **정본 시트**(정면 · 3/4 · 뒷모습 · 표정)를 만들어 두고, 새 그림을 뽑을 때마다 참고로 올린다. 시스템 지시에 화풍 규칙을 고정한다.
- Google 약관상 Nano Banana 출력으로 다른 모델(Scenario 등)을 학습시키지 않는다. 그림 수백 장에서 인물이 흔들리면 그때 학습형 서비스로 옮길지 다시 정한다.
- 아래 §0.1의 조합(Niji 8 · Scenario)은 대안으로 남긴다.

## 0.1 처음 권한 조합 (대안)

| 단계 | 서비스 | 하는 일 |
|---|---|---|
| ① 시안 — 캐릭터 디자인 탐색 | **Midjourney Niji 8** + **Gemini Nano Banana 3**(이미 구독 중) | 만신 · 영웅 · 원귀의 얼굴 · 머리 · 무복을 빠르게 여러 안으로 뽑는다. 같은 지시로 두 서비스를 비교한다 |
| ② 고정 — 우리 화풍과 인물을 학습해 대량 생산 | **Scenario**(1안) · Adobe Firefly 사용자 모델(법적으로 가장 안전한 안) · Layer | ①에서 고른 10~20장으로 「저승굿 화풍」 모델과 영웅별 인물 모델을 학습시켜, 카드 삽화 · 초상 · 원귀를 같은 그림체로 뽑는다 |
| ③ 움직임 | **Keyframe.it**(무료) → 필요하면 Spine | 그림을 부위로 나눠 뼈대를 심고 움직인다. 우리 엔진(PixiJS v8)용 Spine 4.2 형식으로 내보낸다 |
| ④ 정리 · 게임에 넣기 | Claude | 지시문, 받은 그림 정리 · 기록, 게임 화면에 넣기, 일관성 점검 |

Niji 8과 Scenario는 API가 다르다. Niji 8은 API가 없어 디자이너가 직접 돌린다. Scenario는 유료 플랜에 API가 있어, 키를 환경에 등록하면 Claude가 생성과 정리를 자동으로 할 수 있다.

## 1. 서비스별

### 1.1 시안 — 그림체가 좋은 범용 · 애니 특화 생성기

| 서비스 | 무엇 | 같은 인물 유지 | 상업 이용 · 비용 | 출처 |
|---|---|---|---|---|
| **Midjourney Niji 8** | 애니 그림 전용 모델. 2026-11-24 공개. 지금까지 가장 일관되고 빠른 Niji라고 소개된다 | 전용 **편집 모델**: 참조 한 장의 인물을 다른 장면 · 자세로 옮긴다(옛 `--cref`를 대신한다) | 유료 플랜이면 결과물 소유 · 상업 이용. 연매출 100만 달러가 넘는 회사는 Pro($60/월) 이상. 월 $10부터. **API 없음** | [ASCII.jp](https://ascii.jp/en/elem/000/004/454/4454596/) · [AlphaSignal](https://alphasignal.ai/news/midjourney-s-niji-8-rewrites-anime-character-continuity-with-reference-editing) · [Datastudios](https://www.datastudios.org/post/midjourney-niji-8-anime-model-character-editing-plans-from-10) · [Midjourney 약관](https://docs.midjourney.com/docs/terms-of-service) · [상업 이용 안내](https://docs.midjourney.com/hc/en-us/articles/27870375276557-Using-Images-Commercially) |
| **Gemini Nano Banana 3** | Google 최신 이미지 모델. 2026-12-08 정식 공개. Gemini 앱에서 쓴다(AI Pro는 한 번에 10장) | 정밀 편집, 레이어, **투명 배경**(게임 부품에 맞다). 앞 모델(Nano Banana 2)은 인물 5명까지 닮음 유지 | 이미 구독 중이라 추가 비용 없음. 애니 그림체 성능을 다룬 자료는 못 찾았다. **Google 약관: 출력으로 다른 AI 모델을 학습시키지 않는다** | [Google 블로그](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) · [9to5Google](https://9to5google.com/2026/12/08/nano-banana-3-launch/) · [Android Authority](https://androidauthority.com/google-gemini-nano-banana-3-3743990) · [Nano Banana 2](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/) |
| NovelAI V5 | 애니 전용. 2026-08 공개. 여러 인물 한 화면, 일본어 지시, 만화 칸 | 캐릭터 참조 정확도는 **아직 풀리지 않았다**는 보도가 있다 | 현재 상업 약관은 확인 못 함. 애니 그림 게시판으로 학습했다는 논란이 있다 → 보조로만 | [NovelAI 문서](https://docs.novelai.net/en/image/models) · [hashout(일본어)](https://hashout.jp/ai/8369/) |

### 1.2 고정 — 우리 그림으로 화풍 · 인물을 학습시키는 서비스

| 서비스 | 무엇 | 학습 | 상업 이용 · 비용 | 출처 |
|---|---|---|---|---|
| **Scenario** | 게임 자산 전용 플랫폼 | **화풍 모델**(약 10장으로 쓸 만함, 화풍 · 비례 · 시점을 고르게), **인물 모델**(한 인물을 자세 · 표정 · 장면에 걸쳐 유지), 두 인물 모델. 학습 20분~수 시간. Spine · Live2D용 **부위 나눔 시트**도 만든다 | 유료 플랜 결과물은 상업 이용(해지 뒤에도 유지), 무료 플랜 결과물은 안 됨. Creator $12/월~, 2026-11에 Pro $45 · Max $75로 바뀌었다는 보도. API는 유료 플랜 | [인물 모델](https://help.scenario.com/en/articles/train-a-consistent-character-model/) · [화풍 모델](https://help.scenario.com/articles/8374017641-train-a-style-model) · [리깅 시트](https://www.scenario.com/apps/2d-animation-rigging-sheet) · [가격 · 권리](https://help.scenario.com/en/articles/pricing-plans/) · [Toolradar](https://toolradar.com/tools/scenario/pricing) |
| **Adobe Firefly 사용자 모델** | 2026-03 베타. 10~30장으로 화풍이나 한 인물을 학습 | 선 굵기 · 색 · 빛 · 인물 특징을 유지한다고 소개. 애니 그림체는 학습 그림에 달렸다 | **상업 이용을 전제로 설계**, 비공개. Adobe가 사용 허가를 받은 자료로 학습한 모델이라 법적으로 가장 안전한 쪽. 사용자 모델 결과물의 면책 범위는 확인 못 함 | [Adobe 블로그](https://blog.adobe.com/en/publish/2026/03/19/adobe-firefly-expands-video-image-creation-with-new-ai-capabilities-custom-models) · [도움말](https://helpx.adobe.com/firefly/web/firefly-custom-models-in-creative-cloud/train-firefly-custom-models.html) |
| Layer | 게임 스튜디오용 | 참조 세트 → 화풍(Recraft) · LoRA 학습. 캐릭터 · 배경 · 아이템 · UI에 쓴다고 소개. Gemini 이미지 모델도 들어 있다 | 가격은 확인 못 함 | [화풍 학습](https://www.layer.ai/features/style-training) · [IP 일관성 안내](https://layer.ai/blog/ip-consistency-ai-generation-guide-game-studios) |
| 내 컴퓨터에서 돌리는 오픈 모델 | ComfyUI + Illustrious XL · NoobAI-XL + LoRA | 애니 그림체 품질과 통제가 가장 좋다 | 무료지만 GPU 12~16GB 이상, 손이 많이 간다. 애니 그림 게시판으로 학습한 모델이라 **법적 위험**, 체크포인트마다 라이선스가 다르다 → **권하지 않는다** | [InsiderLLM](https://insiderllm.com/guides/best-anime-stylized-checkpoints-local-image-generation/) · [Civitai](https://civitai.com/ecosystems/illustrious) |

### 1.3 움직임 — 그림을 게임에서 움직이기

| 서비스 | 무엇 | 비용 | 출처 |
|---|---|---|---|
| **Keyframe.it** | 브라우저 리깅 · 애니메이션 편집기. 그림 한 장에서 AI가 뼈대를 심고, 글로 동작을 지시한다. **Spine 4.2(spine-pixi-v8)로 내보낸다** — 우리 엔진과 맞다 | 무료(AI 메시만 fal.ai 키로 건당 약 $0.10). Esoteric(Spine 제작사)과는 무관한 독립 프로젝트 | [Keyframe.it](https://keyframe.it.com/) · [PixiJS 연결](https://www.keyframe.it.com/pixi-spine) |
| Spine | 2D 뼈대 애니메이션의 업계 표준 | 유료(무료 플랜 없음) | [Keyframe.it 비교](https://www.keyframe.it.com/spine-alternative) |
| Ludo.ai | 스프라이트 한 장 → 자세 · 동작 묶음 | 유료 | [Game Developer](https://www.gamedeveloper.com/press-release/ludo-ai-upgrades-sprite-generator-with-pose-generator-sequence-and-transition-tools-and-updated-export-options) |

### 1.4 영상 — 트레일러 · 컷신 (게임 안 그림이 아니다)

| 서비스 | 무엇 | 우리에게 | 출처 |
|---|---|---|---|
| **Higgsfield** | 영상 · 이미지 모델 여러 개(Kling 3.0 · Veo 3.1 · Seedance 2.0 · Sora 2 · Wan 2.6 · Hailuo 등)를 구독 하나로 쓰는 플랫폼. 카메라 움직임 프리셋(Cinema Studio), 같은 인물을 잇는 Soul ID(실사 인물 사진 20장 안팎으로 학습), 광고 · 제품 영상 도구 | **맞는 곳**: 상점 트레일러, 홍보용 짧은 영상, 오프닝 · 엔딩 · 해원 장면 같은 몇 초짜리 컷신 — ②에서 만든 완성 그림을 움직이게 한다. **안 맞는 곳**: 캐릭터 디자인 · 카드 삽화 생산(화풍 학습이 없고 Soul ID는 실사 사진 중심), 게임 안 전투 애니메이션(영상은 부위 리그가 아니라 반응할 수 없다). 상업 권리는 유료 플랜, 면책은 엔터프라이즈만이라는 보도. 가격 정보가 출처마다 다르다 | [Higgsfield 블로그](https://higgsfield.ai/blog/tools-for-consistent-ai-characters) · [Soul ID](https://geo.higgsfield.ai/blog/higgsfield-soul-id-character-consistency-ai-videos) · [가격 안내](https://higgsfield.ai/blog/higgsfield-pricing-explained) · [Creatify 리뷰](https://creatify.ai/blog/higgsfield-ai-review-(2026)-is-it-worth-it) |

## 2. 이 결정으로 지켜야 할 것

- **Steam 공시**: 미리 만들어 게임에 넣은 AI 그림은 상점 페이지에 밝힌다. 2026-01 개정 양식은 플레이어가 보는 AI 콘텐츠에 집중하고, 개발 도구의 효율 사용은 대상에서 뺐다. → [PC Gamer](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/) · [VGC](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use)
- **저작권**: AI가 만든 부분은 보호받지 못하고, 사람이 기여한 부분(고르기 · 배열 · 고쳐 그리기)만 보호된다(한국저작권위원회 등록 안내서, 2025). 문체부는 저작권 등록 때 AI 사용을 밝히게 하는 제도를 추진 중이다(2026-11 보도). → **지시문 · 원본 · 고른 과정 · 손본 과정을 그림마다 기록한다.** → [KOCCA](https://www.kocca.kr/trendott/vol04/trend_1.html) · [법률신문](https://www.lawtimes.co.kr/news/articleView.html?idxno=209882) · [ZDNet Korea](https://zdnet.co.kr/view/?no=20261112160345)
- **학습 그림**: 우리 모델은 **우리가 고른 생성물로만** 학습한다. 레퍼런스 작품(니샨 샤먼 · Hauntii · 헤이케 이야기)의 화면은 학습에 넣지 않는다. Gemini 출력은 Google 약관상 모델 학습에 쓰지 않으므로, 학습 세트는 Niji 8이나 Scenario 자체 생성물로 만든다(Midjourney 출력의 학습 사용 조건은 가입 전에 약관에서 확인).
- **지시문**: 작품 · 스튜디오 이름을 넣지 않는다. 특징을 말로 적는다(흰 머리, 가는 갈색 선, 장면마다 한 색조…).
- **이 결정으로 맞지 않게 된 것**: [14 §6.3](14-graphics-pipeline-research.md)의 P1 권장, 「AI 시안 · 출시 금지」 표식과 격리 시험(`tests/ai-lab.test.ts`). 출시용 AI 그림이 들어올 경로(기록 · 공시 문장)를 정할 때 함께 고친다.

## 3. 다음 — 비교 시험

1. 만신 지시문 한 벌(정면 전신 · 3/4 · 강신 · 표정 3) + 원귀 1(물에 젖은 넋) + 카드 1(육환장)을 Niji 8과 Nano Banana 3에 같은 내용으로 넣는다.
2. 결과를 [화면 디자인 캔버스](https://claude.ai/artifact/PiAZVuVQjmzx3HiemByy42)의 그림 자리에 넣어 견준다. 기준: 첫눈의 그림체(선 · 형태 · 그늘), 같은 인물로 보이는가, 98×61 축소에서 읽히는가, 우리 화풍 규칙([15 §3.2](15-style-references.md))에 맞는가.
3. 고른 10~20장으로 Scenario 화풍 모델 + 만신 인물 모델을 학습시키고 시작 카드 12장을 뽑는다.
4. 만신 한 장을 부위로 나눠 Keyframe.it으로 대기 · 공격 동작을 만들어 전투 화면에서 돌려 본다.

## 4. 품질 높이기 — 3D를 거치는 안 (2026-12-11 검토, 시험 전)

계기: 디자이너 「캐릭터 생성에 Tripo 등을 포함해서 퀄리티를 높일 수 있는 방법을 고민해 줘」.

**3D는 출시물이 아니라 "자세 인형"으로 쓴다(판단).** 우리 화풍은 종이 오림 2D이고 움직임은 부위 리그(Keyframe.it)라, 3D 모델을 게임에 그대로 넣을 자리는 없다. 3D가 잘하는 일은 같은 인물을 어느 각도 · 어느 자세로든 비율과 무구가 흔들리지 않게 돌려 보는 것이다. 이미지 모델에는 인물의 3D 모형이 없어서 각도와 자세가 바뀔 때 얼굴 · 옷 · 무구가 흔들린다([Apatero](https://www.apatero.com/blog/ai-character-turnaround-sheet-generation-guide-2026) ⚠️). 정본 시트를 고정한 뒤 각 각도를 자세 뼈대나 인형 렌더에 맞춰 뽑는 것이 2026년 흔한 순서라고 한다([Wireflow](https://www.wireflow.ai/blog/how-to-design-characters-with-ai-for-games-and-animation) ⚠️).

| 단계 | 도구 | 하는 일 |
|---|---|---|
| ① 정본 시트 | Nano Banana 3 | 영웅마다 정면 · 3/4 · 뒷모습 · 표정 · 무구. 검수(art-critic) → 디자이너가 고른다 |
| ② 3D 인형 | Tripo(대안 Meshy · Rodin · TRELLIS) | 시트의 정면 · 옆 · 뒤를 여러 장 입력으로 3D를 만들고 자동 리그 |
| ③ 자세 렌더 | Tripo 자세 · 동작 또는 이 작업 환경의 three.js 렌더 | 카드 자세(치기 · 겨누기 · 부르기 · 막기 · 쉬기 …)를 게임 카메라(오른쪽을 보는 3/4 옆모습)로, 그늘 없는 회색 인형으로 렌더 |
| ④ 2D로 다시 그리기 | Nano Banana 3 | 기준 그림 + 정본 시트 + 자세 렌더 세 장을 넣고 「자세 · 비율 · 구도만 셋째 그림을 따르고, 질감 · 그늘은 따르지 않는다」 |
| ⑤ 검수 | art-critic(Fable) | 같은 카드를 3D 경유 / Nano Banana만으로 뽑아 블라인드로 견준다 |

**조심할 것**
- 가는 부분(갓 챙 · 부채 · 방울 · 육환장 고리 · 화승총 · 한삼 · 긴 머리)은 이미지→3D가 약하다. 무구는 3D에서 빼고 ④에서 그리게 하는 편이 낫다(판단). 이미지→3D 입력은 A자세나 T자세 그림이 깨끗한 형태를 준다고 한다([Tripo 가이드](https://www.tripo3d.ai/game-development/blueprint-converting-2d-concept-art-to-3d-models-ai-game-development) ⚠️ 업체 자료).
- 3D 렌더의 그늘 · 질감이 2D 그림에 옮아 3D처럼 보일 수 있다 → 렌더는 평면 회색, 지시문에 「자세만」을 못 박는다.
- Tripo: API는 생성 · 텍스처 · 리토폴로지 · 부위 나누기 · 리그 · 동작까지 다룬다. **무료 요금제 결과물은 상업 사용이 안 되고**, 웹 도구(Tripo Studio)와 API는 따로 파는 별개 사업이라 Studio 요금제가 API 사용을 덮지 않는다([Tripo 상업 사용](https://www.tripo3d.ai/blog/commercial-use-ai-3d-models) · [크레딧 안내](https://www.tripo3d.ai/getting-started/zero-to-3d-getting-started-credits-pricing-guide)). Pro 월 $19.90 · 3,000크레딧이라는 2차 자료가 있다 ⚠️. 가입 전 공식 가격 · 약관, 그리고 올린 그림을 학습에 쓰는지 다시 확인한다.
- Nano Banana 결과를 Tripo에 넣어 3D를 만드는 것은 추론 입력이지 다른 모델 학습이 아니다(Google 약관의 학습 금지와 별개, 판단).
- **Hunyuan3D는 쓰지 않는다**: 라이선스의 「사용 지역」이 유럽연합 · 영국 · 한국을 뺀다([Hunyuan3D-2 LICENSE](https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE)). 2.1 · Omni도 같은 조항이라는 2차 자료가 있다 ⚠️([DeepWiki](https://deepwiki.com/Tencent-Hunyuan/Hunyuan3D-Omni/6.1-licensing-and-legal)).
- 3D 도구끼리의 비교는 거의 업체 자료라 믿을 만한 기준이 없다([Scenario 비교](https://help.scenario.com/en/articles/comparing-generative-3d-models/) · [3D AI Studio](https://www.3daistudio.com/3d-generator-ai-comparison-alternatives-guide/best-image-to-3d-tools-2026) ⚠️). 같은 정본 시트를 두세 도구에 넣어 직접 본다.

**3D 없이도 되는 것(바로 할 수 있다)**
- 여러 장 뽑고 고르기: 대상마다 3~4장 → art-critic이 순위 → 디자이너는 상위만 본다. 고칠 점은 지시 한 줄로 한 번만 다시(항목당 재시도 1회, [14 §6](14-graphics-pipeline-research.md)).
- 참고 이미지 쌓기: 기준 그림 + 고른 정본 시트 + (있으면) 자세 참고를 늘 함께 넣는다.
- 고칠 곳만 고치기: 다시 뽑지 않고 같은 그림에 「왼손만 다섯 손가락으로」처럼 편집한다.
- 마무리만 4K: 시안은 2K, 고른 것만 4K로 다시 뽑아 줄여 쓴다.

**v1 시트 검수(2026-12-11)에서 본 문제와 맞는 수단** — 3D는 「같은 인물을 다른 각도 · 자세로」 문제만 고친다(판단).

| 검수에서 나온 문제 | 3D로 고쳐지나 | 맞는 수단 |
|---|---|---|
| 정면 · 3/4 · 뒷모습에서 머리 모양 · 무구 위치가 바뀜(탈꾼 머리 모양 셋, 잽이 · 박수 뒷모습에 무구 없음) | 고쳐진다 | 3D 인형으로 세 각도를 렌더 → ④ 다시 그리기 |
| 카드 자세 · 움직임용 시트(§1.1)에서 비율 · 무구가 흔들릴 위험 | 고쳐진다 | 리그된 인형을 그 자세로 돌려 렌더 |
| 얼굴 클로즈업 셋의 나이 · 골격이 바뀜 | 조금 | 고른 얼굴 한 장을 늘 참고로 함께 넣는다. 3D는 작은 얼굴을 잘 잡지 못한다 |
| 쓰개 · 옷 윤곽이 겹침(넓은 챙 다섯, 붉은 긴 조끼 셋) | 못 고친다 — 설계 문제 | **실루엣 먼저**: 8명을 검은 실루엣으로 한 장에 나란히 뽑아, 겹치지 않는 윤곽부터 고른다 |
| 지시를 따르지 않은 무구 · 쓰개(깃털 모자, 근대 소총, 넓은 패랭이) | 못 고친다 | **실물 참고**: 공개 라이선스 박물관 유물 사진(화승총 · 패랭이 · 전립 등)을 참고 그림으로 넣는다. 라이선스는 한 장씩 확인 |
| 굵은 외곽선 · 셀 음영, 인물에서 종이 오림 층이 사라짐 | 못 고친다 — 3D 그늘이 옮으면 더 나빠진다 | **화풍 따로 입히기**: 디자인을 고른 뒤 기준 그림 화풍으로 다시 칠하는 편집을 한 번 |
| 기준 그림 만신의 흰 갓 · 매듭단추 · 붉은 조끼가 다른 영웅에게 옮아 붙음(v2 박수 · 탈꾼, 넓은 챙 쏠림의 원인으로 보인다) | 못 고친다 | **기준 그림 바꾸기**: 화풍 기준을 차림이 없는 그림(같은 화풍의 장면 · 소품)으로 바꾸거나, 영웅 시트에서는 기준 그림을 「선 · 질감만」으로 못 박는다. 시험 필요 |

순서(제안): 실루엣 라인업 → 실물 참고 + 화풍 입히기 → 포수로 Tripo 시험. 앞의 둘은 3D 없이 지금 할 수 있다.

**시험(제안)**: 영웅 하나(포수 — 무구가 길고 실루엣이 단순하다)로 ①~⑤를 한 번 돌려, 카드 다섯 장을 3D 경유와 Nano Banana만으로 각각 뽑아 art-critic이 블라인드로 견준다. 3D 경유가 일관성에서 뚜렷이 낫지 않으면 3D는 접는다.

## 변경 기록

| 날짜 | 변경 |
|---|---|
| 2026-12-25 | §0: 디자인 도구를 일마다 고른다(디자이너). 캐릭터 시트 서비스의 사용량 · 품질 조사는 [17 §5](17-character-presentation.md) |
| 2026-12-12 | §4: v2 검수 반영 — 기준 그림의 차림이 옮아 붙는 문제와 수단 |
| 2026-12-12 | §4: v1 시트 검수의 문제별로 3D가 고치는 것 · 못 고치는 것과 맞는 수단(실루엣 먼저 · 실물 참고 · 화풍 입히기), Hunyuan3D 제외(라이선스 지역) |
| 2026-12-11 | §4 품질 높이기 — 3D(Tripo 등)를 자세 인형으로 거치는 안, 3D 없이 되는 것, 시험 제안 |
| 2026-12-11 | Claude가 Nano Banana 3를 직접 부르는 흐름(§0) — 첫 결과는 화면 시안 3장([15 §3.3](15-style-references.md)) · 캔버스 주소 바꿈(처음 캔버스는 링크가 끊김) |
| 2026-12-11 | **분담 결정**: 디자인은 Nano Banana 3, 게임 안 움직임은 레이어 나누기 → Keyframe.it 리그, 영상은 Higgsfield (§0) |
| 2026-12-11 | 영상 서비스(Higgsfield) 추가 — 트레일러 · 컷신용 |
| 2026-12-11 | 첫 판. 디자이너가 사람 작가를 배제함 → 캐릭터 디자인 · 작화 특화 AI 서비스 조사(시안 · 고정 · 움직임), 권하는 조합, 지킬 것, 비교 시험 |
