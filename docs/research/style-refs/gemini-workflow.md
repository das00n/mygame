# Gemini 앱과 Flow로 화풍 시안을 직접 뽑는다

> 작성 2026-12-07 · 상태: **조사 완료, 실기 시험 전** · 범위: 단계 0 화풍 실험실([docs/14 §6.1](../../14-graphics-pipeline-research.md))의 API 경로가 선불 크레딧 문제(HTTP 402, `docs/design/ai-lab/manifest.json`)로 막혀, 구독 중인 Gemini 앱에서 손으로 시안을 뽑는 경로를 정리한다.
> **링크는 모두 2026-12-07에 열어 확인했다.** 예외 표시는 두 가지다. "(검색 요약만)"은 원문을 열지 못하고 검색 결과 요약으로만 본 것이고, "(docs/14 재인용)"은 [docs/14](../../14-graphics-pipeline-research.md)의 출처를 이번에 다시 열지 않은 것이다.
> ⚠️ = 공식 문서로 확인하지 못했거나, 출처끼리 엇갈리거나, 제3자 한 곳의 주장이다. **법률 자문이 아니다.**
> 디자이너의 요금제는 모른다. AI Pro로 가정하고, 비교는 모든 등급을 다룬다.

---

## 0. 한눈에

- **그리는 모델.** 앱 기본은 **Nano Banana 2**(무료)이고, 유료 요금제는 **Nano Banana 2.1**을 쓴다. 더 정밀한 **Nano Banana Pro**는 유료 요금제에서 그림마다 **"Redo with Pro"**로 다시 그릴 때만 쓴다. 모델을 Flash-Lite로 두면 **Nano Banana Lite**가 그리는데, 이 모델은 여러 장 참고와 반복 편집용이 아니다 ([Gemini 이미지 소개](https://gemini.google/overview/image-generation/); [도움말: 이미지 생성·편집](https://support.google.com/gemini/answer/14286560?hl=en)).
- **한도.** 2026-05-17부터 앱은 **"계산량 기반"** 한도다. **5시간마다 다시 차고 주간 상한이 있다.** 그림 장수는 더 이상 공개하지 않는다. AI Pro는 무료의 4배, Ultra는 Pro의 5배·20배다. 그림 생성은 한도를 빨리 쓰는 "프리미엄 기능"이다 ([한도 페이지](https://support.google.com/gemini/answer/16275805?hl=en); [한도 변경 안내](https://support.google.com/gemini/answer/17004136?hl=en)). 반면 **Flow는 하루 장수를 공개한다.** AI Pro는 Nano Banana Pro 하루 100장, Nano Banana 2.1(+Lite) 하루 1,000장이고, **크레딧을 쓰지 않는다** ([Flow 도움말: 이미지](https://support.google.com/flow/answer/16729550?hl=en)).
- **스케치와 화풍 참고를 함께 올릴 수 있다.** 앱은 한 프롬프트에 **파일 10개**까지 받는다 ([도움말: 파일 올리기](https://support.google.com/gemini/answer/14903178?hl=en)). 모델 자체는 최대 14장을 받는다 ([Nano Banana Pro 발표](https://blog.google/innovation-and-ai/products/nano-banana-pro/); [the-decoder: 2.1](https://the-decoder.com/googles-new-image-model-nano-banana-2-1-generates-better-images-for-less-money/)). Google 공식 요령도 "그림 A는 자세, 그림 B는 화풍"처럼 **장마다 역할을 정하라**고 한다 ([Nano Banana Pro 요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)).
- **비율.** 앱에는 비율 단추가 없고 **프롬프트에 적는다.** Flow에는 비율 설정이 있다. **16:10은 지원 목록에 없다.** 카드는 16:9로 뽑아 좌우를 5%씩 자르고, 인물은 3:4로 바로 뽑는다 ([Google Cloud 프롬프트 안내](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)).
- **Gem은 끝났다.** 개인 계정의 Gem은 2026-11-17에 읽기 전용이 되었고, **2026-12-17에 사라진다.** 뒤를 잇는 것은 **skills**(`/이름`으로 부르는 재사용 지시문)다 ([Gem → skills 전환](https://support.google.com/gemini/answer/18560919?hl=en)). §8의 지시문 초안은 skill용으로 썼다.
- **워터마크.** **한국에서는 AI Ultra만** 앱의 보이는 워터마크를 끌 수 있고, 나머지 등급은 자동으로 붙는다 ([워터마크 설정](https://support.google.com/gemini/answer/17405358?hl=en)). Flow에서는 **Ultra 20x만** 끌 수 있다 ([Flow 워터마크](https://support.google.com/flow/answer/16353333?hl=en)). 보이지 않는 **SynthID**와 **C2PA 출처 정보**는 어느 등급이든 언제나 남는다.
- **상업 이용.** Google 약관은 생성물의 **소유권을 주장하지 않는다** ([Google 서비스 약관](https://policies.google.com/terms?hl=en)). 그런데 Google 일본의 공식 글은 "광고를 포함한 상업 이용에는 Workspace with Gemini나 Vertex AI를 쓰라"고 적었다 ⚠️ ([Google Gemini 공식 note, 2025-09-12](https://note.com/google_gemini/n/n1afcbf4d5275)). **내부 시안으로만 쓰고 출시하지 않는** 우리 계획에서는 문제가 작다.
- **Steam.** 공시 대상은 "게임과 함께 출시되어 **플레이어가 소비하는** 콘텐츠"다 ([Steamworks: Content Survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)). 내부 시안은 이 정의에 들지 않는다. 다만 상점 페이지·마케팅·데브로그에 쓰거나, 작가가 AI 그림 위에 덧칠하면 공시 대상이거나 회색 지대가 된다(§5).
- **권장 흐름.** **화풍 탐색은 Gemini 앱**에서 한다(대화로 고치기, skill로 고정 문구 붙이기). **양을 뽑을 때는 Flow**를 쓴다(비율·장수 설정, 공개된 하루 한도, 생성 기록과 프롬프트 보관). 결과는 저장소의 격리 폴더 `docs/design/ai-lab/`에 이름 규칙대로 올리고, Claude가 자르기·「AI 시안 · 출시 금지」 도장·장부·갤러리·비평을 맡는다. **최종 그림은 작가가 코드 스케치와 화풍 지침서를 보고 새로 그린다.** AI 그림을 밑그림으로 쓰지 않는다.

---

## 1. 요금제별 비교 (2026-12-07 기준)

| 항목 | 무료 | AI Plus | **AI Pro** | AI Ultra (5x / 20x) |
|---|---|---|---|---|
| 월 요금, 한국 | ₩0 | ₩7,500 | ₩29,000 ⚠️ | ₩119,000 / ₩300,000 |
| 월 요금, 미국 | $0 | $4.99 | $19.99 | $99.99 / $199.99 |
| 앱 사용 한도 (계산량 기반) | 표준 | 표준 × 2 | 표준 × 4 | Pro × 5 / Pro × 20 |
| 한도 갱신 | 5시간마다 다시 차고 주간 상한이 있음 (전 등급) | ← | ← | ← |
| 앱 기본 그림 모델 | Nano Banana 2 | Nano Banana 2.1 | Nano Banana 2.1 | Nano Banana 2.1 |
| 앱의 Nano Banana Pro | 없음 | "Redo with Pro" | "Redo with Pro" | "Redo with Pro" |
| 한 프롬프트 첨부 | 10개 | 10개 | 10개 | 10개 |
| 앱 대화 맥락 | 32k 토큰 | 128k | 1M | 1M |
| 앱 내려받기 해상도 | 1K ⚠️ | 2K ⚠️ | 2K ⚠️ | 2K ⚠️ |
| 앱 보이는 워터마크, **한국** | 자동, 끌 수 없음 | 자동 | 자동 | 설정에서 끌 수 있음 |
| Flow: Nano Banana Pro | 하루 20장 | 하루 100장 | 하루 100장 | 하루 500장 |
| Flow: Nano Banana 2.1 + Lite (합산) | 하루 400장 | 하루 1,000장 | 하루 1,000장 | 하루 1,000장 |
| Flow: 업스케일 | 2K 하루 200장 | 2K 200장 | 2K 200장 | 2K 200장 + 4K 200장 |
| Flow 보이는 워터마크, **한국** | 자동 | 자동 | 자동 | 5x 자동 / 20x 끌 수 있음 |
| Flow 크레딧 (영상용, 그림은 안 씀) | 하루 50 | 월 200 | 월 1,000 | 월 10,000 / 25,000 |
| Docs·Slides의 Gemini | — | Gmail 등 | Docs·Sheets·Slides·Vids | Pro와 같음 |
| skills (옛 Gem) | 만 18세 이상 개인 계정 | ← | ← | ← |
| SynthID + C2PA | 항상 | 항상 | 항상 | 항상 |
| *(폐지된 옛 표기) 앱 그림 하루 장수* | *20* | *50* | *100* | *1,000* |

출처
- 요금: [gemini.google 미국 구독](https://gemini.google/subscriptions/?hl=en), [한국 구독](https://gemini.google/kr/subscriptions/?hl=ko). 한국 페이지에는 AI Pro의 원화 가격이 보이지 않았다. ₩29,000은 제3자 정리다 ⚠️ ([위키독스 블로그](https://wikidocs.net/blog/@ai_agent_skill/34428/), 검색 요약만). AI Plus의 미국 가격은 9to5Google 5월 기사에 $7.99로 나와 공식 페이지($4.99)와 엇갈린다 ⚠️ ([9to5Google](https://9to5google.com/2026/02/21/google-ai-pro-ultra-features/)).
- 한도·맥락·모델: [한도 페이지](https://support.google.com/gemini/answer/16275805?hl=en), [한도 변경 안내](https://support.google.com/gemini/answer/17004136?hl=en), [Gemini 이미지 소개](https://gemini.google/overview/image-generation/). Ultra 두 등급(월 $100 신설, $250 → $200 인하)은 [9to5Google 2026-05-19](https://9to5google.com/2026/05/19/google-ai-ultra-100/)와 [구글코리아 블로그 2026-05-19](https://blog.google/intl/ko-kr/company-news/technology/google-ai-subscriptions-kr/)에 있다.
- 첨부 10개: [도움말: 파일 올리기](https://support.google.com/gemini/answer/14903178?hl=en).
- 내려받기 해상도: 도움말에 "AI 요금제는 2K, 없으면 1K"라고 적혀 있다는 검색 요약이 여럿 있다. 하지만 오늘 연 [도움말](https://support.google.com/gemini/answer/14286560?hl=en) 본문에는 해상도 문장이 없었다 ⚠️. Google DeepMind 안내는 "제품의 해상도 드롭다운에서 2K·4K로 업스케일하라"고 적는다 ([프롬프트 안내](https://deepmind.google/models/gemini-image/prompt-guide/)). 앱에서 직접 확인해야 한다.
- 워터마크: [앱 워터마크 설정](https://support.google.com/gemini/answer/17405358?hl=en), [Flow 워터마크](https://support.google.com/flow/answer/16353333?hl=en).
- Flow 한도·크레딧: [Flow 도움말: 이미지](https://support.google.com/flow/answer/16729550?hl=en), [Flow 크레딧](https://support.google.com/flow/answer/16526234?hl=en). Flow는 **한국에서 쓸 수 있고, 만 18세 이상**이어야 한다 ([Flow 국가](https://support.google.com/flow/answer/16353544?hl=en)).
- 옛 하루 장수(2026-05 이전): 제3자 정리 ⚠️ ([izzedo 2026-11-29 갱신](https://www.izzedo.chat/blog/nano-banana-price-and-limits)). 지금 한도와 비교하는 데 쓰지 않는다.
- 12월 1일 갱신 뒤 Ultra 사용량이 크게 줄었다는 사용자 보고가 있다 ⚠️ ([Android Authority 2026-12-04](https://androidauthority.com/gemini-ai-ultra-usage-reduction-3743159), 검색 요약만). 공식 페이지에도 **"한도는 예고 없이 바뀔 수 있다"**고 적혀 있다.

**AI Pro 디자이너에게 주는 뜻.** 앱에서 하루에 몇 장을 뽑을 수 있는지는 미리 알 수 없다. 많이 뽑는 날은 **Flow**로 옮긴다. Flow는 Pro로 Nano Banana Pro 100장, 2.1 1,000장이 하루 한도이고, 실패하거나 안전 필터에 막힌 생성은 세지 않는다. 한도는 그 모델로 처음 생성한 때부터 24시간 뒤에 다시 찬다 ([Flow 도움말](https://support.google.com/flow/answer/16729550?hl=en)).

---

## 2. 기능 상세

### 2.1 어떤 모델이 그리나

| 모델 | 정체 | 앱에서 쓰는 법 |
|---|---|---|
| Nano Banana (원조) | Gemini 2.5 Flash Image, 2025-08 | 지금은 앱 기본이 아니다 |
| **Nano Banana Pro** | Gemini 3 Pro Image, 2025-11-20 발표. 참고 그림 14장까지, 인물 5명 일관, 2K·4K | 유료 요금제에서 그림의 More 메뉴 → **Redo with Pro** ([발표](https://blog.google/innovation-and-ai/products/nano-banana-pro/); [도움말](https://support.google.com/gemini/answer/14286560?hl=en)) |
| **Nano Banana 2** | Gemini 3.1 Flash Image, 2026-02-26 발표. 이때 앱의 Fast·Thinking·Pro 모드 모두에서 Nano Banana Pro를 대신했다. 인물 5명·물체 14개 일관, 512px~4K | Gemini 모델을 Flash나 Pro로 두면 쓰인다. 무료 기본 ([발표](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/)) |
| **Nano Banana 2.1** | Gemini 3.6 Flash 기반, 2026-10-06 발표. 참고 그림 14장(인물 4·물체 10), 마스크 편집, 4K, 최대 8:1 | 유료 요금제의 기본 ([Gemini 이미지 소개](https://gemini.google/overview/image-generation/); [the-decoder](https://the-decoder.com/googles-new-image-model-nano-banana-2-1-generates-better-images-for-less-money/); [Decrypt](https://decrypt.co/380257/google-launches-nano-banana-2-1)) |
| Nano Banana Lite | Flash-Lite 모델을 고르면 쓰인다 | **여러 장 참고와 반복 편집용이 아니다.** 우리 작업에는 쓰지 않는다 ([도움말](https://support.google.com/gemini/answer/14286560?hl=en)) |

- 소개 페이지는 유료 요금제에 2.1을 준다고 적고, 도움말은 Flash·Pro에서 "Nano Banana 2"가 쓰인다고 적는다. 이름 갱신이 늦어진 것으로 보인다 ⚠️.
- 도움말에는 "Nano Banana 2의 **하루 할당량**을 다 쓰면 Pro로 다시 그릴 수도 없다"는 문장이 아직 남아 있다. 그러니 계산량 기반 한도 안에도 그림 전용 상한이 따로 있을 수 있다 ⚠️ ([도움말](https://support.google.com/gemini/answer/14286560?hl=en)).
- Nano Banana 3 Pro가 연말에 나온다는 소문이 있지만, 12월 1일 기준으로 발표된 것은 없다 ⚠️ (검색 요약만).

### 2.2 스케치와 화풍 참고를 함께 올리기

- **된다.** 도움말은 "여러 이미지를 올리고 그것을 바탕으로 새 이미지를 만들어 달라고 할 수 있다"고 적고, 이미지를 만들 때 참고로 올릴 수 있다고 안내한다 ([도움말](https://support.google.com/gemini/answer/14286560?hl=en)).
- **앱의 상한은 한 프롬프트에 파일 10개다.** 폴더를 올리면 안의 파일 하나하나가 10개에 들어간다. 이미지 한 장은 100MB까지다 ([도움말: 파일 올리기](https://support.google.com/gemini/answer/14903178?hl=en)). Google도 입력 장수가 "제품마다 다르다(6~14장)"고 적는다 ([요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)).
- **공식 예시가 우리 경우와 같다.** Google Cloud 안내는 "첨부한 냅킨 스케치를 **구조**로, 첨부한 천 견본을 **질감**으로 삼아"라는 예를 들고, 공식을 `[참고 그림] + [관계 지시] + [새 장면]`으로 정리한다 ([Google Cloud 안내, 2026-03-06](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)). 요령 7가지 글은 "Image A는 자세, Image B는 화풍, Image C는 배경"처럼 **장마다 역할을 정하라**고 한다 ([요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)).
- **권장 장수: 스케치 1 + 화풍 참고 3~5 (+ 인물 설정화 1).** 참고가 6장쯤에서 효과가 멈추고 10장을 넘으면 오히려 나빠진다는 시험 보고가 있다 ⚠️ ([laozhang 2026-02-22](https://blog.laozhang.ai/en/posts/nano-banana-pro-face-consistency-guide), 방법 미공개).

### 2.3 비율과 해상도

- **지원 비율**: 1:1, 3:2, 2:3, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9. 3.1 Flash 계열은 1:4, 4:1, 1:8, 8:1도 낸다 ([Google Cloud 안내](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)). **16:10은 없다.**
- **앱**: 비율은 프롬프트로 정한다. 공식 소개 페이지의 예는 "2:3 aspect ratio"다 ([Gemini 이미지 소개](https://gemini.google/overview/image-generation/)). 옛 모델에서는 비율이 무시되고 1:1로 나왔다는 보고가 있으니, 결과 크기를 확인해야 한다 ⚠️ ([Google AI 개발자 포럼, 2.5 Flash Image](https://discuss.ai.google.dev/t/gemini-2-5-flash-nano-banana-auto-aspect-ratio-issue-output-image-has-different-aspect-ratio/108225), 검색 요약만).
- **Flow**: 이미지 설정에 "Image aspect ratio"와 "Number of outputs"가 있다. 기본 모델은 Nano Banana Pro다 ([Flow 도움말](https://support.google.com/flow/answer/16729550?hl=en)).
- **카드(16:10)**: 16:9로 뽑아 **좌우를 5%씩 잘라 16:10**으로 만든다. 지금 생성기(`tools/art/stylelab/generate.py`의 `finish`)도 같은 방식이다. 카드 규칙의 초점 안전 영역(가로 10~90%)은 이 자르기에도 남는다([docs/11 §4.2](../../11-card-art.md)).
- **인물 설정화(3:4)**: 3:4로 바로 뽑는다.
- **해상도**: 모델은 1K·2K·4K를 낸다 ([요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)). 앱에서 실제로 내려받는 크기는 위 표처럼 확인이 필요하다 ⚠️. Flow는 2K 업스케일을 하루 200장 주고, 4K는 Ultra만 쓸 수 있다. 시안에는 2K면 충분하다. 작가에게 넘기는 마스터 크기 1600×1000은 사람 그림 기준이다([docs/11 §6](../../11-card-art.md)).

### 2.4 여러 턴에 걸친 편집

- 앱에서 만든 그림이나 올린 그림을 대화로 계속 고칠 수 있다(만 18세 이상) ([도움말](https://support.google.com/gemini/answer/14286560?hl=en)).
- Google은 대화로 다듬되, **바꾸지 말 것을 분명히 적으라**고 권한다. 문장으로 영역을 지정해 그 부분만 고치는 "의미 마스킹"도 된다 ([Google Cloud 안내](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)). Nano Banana 2.1은 "한 영역을 표시하면 그 영역만 바뀌는" 마스크 편집을 더했다 ([Decrypt](https://decrypt.co/380257/google-launches-nano-banana-2-1)).
- Google 스스로 한계를 적어 둔다. 편집을 거듭하면 인물 일관성이 흔들릴 수 있고, 합성이나 조명 변경에서 부자연스러운 흔적이 생기며, 작은 글자와 세부는 틀릴 수 있다 ([요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)).
- Flow에서는 편집해도 원본이 남는다. History 패널에 이전 판과 그때 쓴 프롬프트가 쌓이고, 여러 장을 한꺼번에 편집할 수 있다 ([Flow 도움말](https://support.google.com/flow/answer/16729550?hl=en)). Flow 2월 개편으로 올가미 선택과 그림 위에 직접 그려 고칠 곳을 표시하는 기능도 생겼다 ([Google Labs 블로그 2026-02-25](https://blog.google/innovation-and-ai/models-and-research/google-labs/flow-updates-february-2026/)).

### 2.5 Gem은 skills로 바뀌었다

- **일정(개인 계정, 만 18세 이상)**: 2026-11-17에 Gem이 읽기 전용이 되었고, **2026-12-17에 Gem과 그 파일이 사라진다.** Gem은 skill로 자동으로 옮겨진다. Gem에 넣어 둔 파일은 12-17 전에 내려받을 수 있다 ([Gem → skills 전환](https://support.google.com/gemini/answer/18560919?hl=en)). Workspace 계정은 2027년 3월·6월이다.
- **skill이란**: 재사용할 지시문이다. 채팅창에 `/` + 이름으로 부른다(곧 `@`로 바뀐다). **여러 skill을 한 채팅에 겹쳐 쓸 수 있다.** 글·PDF·**이미지**를 참고 파일로 넣을 수 있고, 파일 상한은 100MB다. skill에서는 영상 만들기, 음악 만들기, Canvas, Deep Research, Guided Learning을 쓸 수 없다 ([전환 안내](https://support.google.com/gemini/answer/18560919?hl=en); [skills 발표 2026-09-30](https://blog.google/products-and-platforms/products/gemini/automate-tasks-with-skills/)).
- **그림 만들기가 skill 안에서 되는지는 확인하지 못했다** ⚠️. 안 되는 기능 목록에 그림 만들기는 없다. 하지만 skill에 넣은 화풍 참고 이미지가 **그림 모델에 실제로 전달되는지**도 문서에 없다. 첫날 시험 항목이다(§7 단계 2).
- skills는 "활동 기록(Keep Activity)"을 켜야 쓸 수 있다는 보도가 있다 ⚠️ ([TechRepublic](https://www.techrepublic.com/article/news-gemini-gems-skills-migration/), 검색 요약만). 그렇다면 대화가 학습과 사람 검토에 쓰일 수 있다(§4.4).
- **쓸모.** 화풍 블록을 한 번 적어 두고 `/저승굿화풍`으로 붙인다. 카드마다 같은 문장이 정확히 들어가므로 **화풍이 흔들리는 원인 하나(문구가 조금씩 바뀌는 것)를 없앤다.** skill이 그림 생성을 못 부르면, skill이 최종 영어 프롬프트만 내고 디자이너가 그것을 이미지 만들기에 붙여 넣는 방식으로 쓴다(§8).

### 2.6 Flow는 Whisk를 흡수했고 구독에 들어 있다

- **Whisk는 2026-04-30에 종료**되었고, 그 기능은 Flow로 옮겨졌다. 서랍에 남은 작업은 지워졌다 ([Workspace Updates](https://workspaceupdates.googleblog.com/2026/03/whisk-is-moving-to-flow-on-april-30-2026.html)). Whisk의 "주제·장면·화풍" 세 칸 입력이 Flow의 어느 기능에 대응하는지는 공식 문서에 없다 ⚠️.
- **Flow의 그림 기능** ([Flow 도움말: 이미지](https://support.google.com/flow/answer/16729550?hl=en)):
  - 모델 고르기(Nano Banana Pro / 2.1 / 2 Lite), 비율, 한 번에 뽑을 장수
  - **재료(ingredients)**: 참고 그림을 끌어 넣거나 `@이름`으로 프로젝트 자산을 부른다. 최대 장수는 문서에 없다 ⚠️ (첫날 확인 항목).
  - **캐릭터**: 그림 1~2장을 묶어 `@이름`으로 다시 부른다 ([Flow 프로젝트·캐릭터](https://support.google.com/flow/answer/16935308?hl=en))
  - **에이전트 모드**: "이 그림의 변형 20장을 조명만 바꿔서"처럼 여러 장을 한꺼번에 시킬 수 있다
  - 프로젝트·컬렉션, 자연어 검색, 타일에 프롬프트 표시, 생성 기록
  - **Google Takeout 내보내기**: 그림과 함께 **프롬프트, 요청한 비율, 모델 이름, 편집 이력**이 나온다 ([Flow 데이터 내려받기](https://support.google.com/flow/answer/17571126?hl=en)). 추적표를 맞추는 데 쓸 수 있다.
- **구독 포함 여부**: 무료로도 쓸 수 있고, 유료 요금제는 그림 한도가 더 크다. 그림 생성은 크레딧을 쓰지 않는다(위 표).
- Flow의 "Tools"(재사용 도구) 기능으로 고정 프롬프트를 둘 수 있는지는 도움말을 열지 못해 확인하지 못했다 ⚠️.

### 2.7 Docs·Slides·Google Pics

- **Slides**: 삽입 → Help me visualize → 이미지. 모델은 Gemini 3 Pro Image이고, 비율은 1:1·16:9·9:16뿐이다. **참고 그림을 올리는 방법이 문서에 없고, "생성한 이미지는 Slides와 Vids 안에서만 쓰라"고 적혀 있다** ([Slides 도움말](https://support.google.com/docs/answer/16443280?hl=en)). 시안 생성에는 맞지 않는다. 고른 시안을 붙여 **화풍 비교 보드**를 만드는 데는 쓸 수 있다.
- **Docs**: 앱에서 만든 그림을 More → Docs로 내보낼 수 있다 ([도움말](https://support.google.com/gemini/answer/14286560?hl=en)).
- **Google Pics** (2026-09-01): Nano Banana 기반 이미지 편집 도구다. AI Pro·Ultra에 출시되었다. 물체를 분리해 그것만 고치고, 그림 속 글자를 고치며, 한 프롬프트로 여러 안을 낸다. Docs·Slides에 붙는다 ([Google 블로그](https://blog.google/products-and-platforms/products/workspace/google-pics/)). 참고 그림이나 화풍 기능은 문서에 없다 ⚠️. 부분 수정 보조로만 볼 만하다.

---

## 3. 워터마크와 출처 표시

| 층 | 무엇 | 끌 수 있나 |
|---|---|---|
| 보이는 워터마크 (Gemini 반짝이) | 그림 구석의 표시 | **2026-08-14부터 설정 → Media Watermark에서 끌 수 있다.** 단 **인도·한국·베트남에서는 AI Ultra 구독자에게만** 이 설정이 보이고, 나머지는 자동으로 붙는다 ([워터마크 설정](https://support.google.com/gemini/answer/17405358?hl=en); [GIGAZINE 2026-08-17](https://gigazine.net/gsc_news/en/20260817-google-visible-watermarks/); [SEJ](https://searchenginejournal.com/google-lets-you-turn-off-visible-watermarks-in-gemini/586145)). 직장·학교 계정에는 이 설정이 없다(검색 요약만). |
| Flow의 보이는 워터마크 | 그림·영상 표시 | 프로필 메뉴의 "Visible watermarking". 인도·한국·베트남에서는 **Ultra 20x가 아니면 자동** ([Flow 워터마크](https://support.google.com/flow/answer/16353333?hl=en)) |
| **SynthID** | 화소 속에 넣는 보이지 않는 워터마크. Gemini 앱에서 만들거나 편집한 모든 매체에 들어간다 | 끌 수 없다 |
| **C2PA 콘텐츠 자격 증명** | 출처 메타데이터. Nano Banana Pro 그림에는 2025-11-20 주부터 앱에서 넣었다. 설정 페이지는 보이는 워터마크를 꺼도 C2PA가 남는다고 적는다 | 끌 수 없다. 다만 메타데이터라 다시 저장하면 빠질 수 있다(판단) |

- **검증**: Gemini 앱에 그림을 올리고 "Google AI로 만든 것인가?"라고 물으면 SynthID를 확인한다 ([Google 블로그 2025-11-20](https://blog.google/technology/ai/ai-image-verification-gemini-app/)). C2PA 검증도 앱에 넣는 중이다 ([Nano Banana 2 발표](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/)).
- **SynthID의 견고함**: DeepMind는 필터, 색 변경, 손실 압축 뒤에도 남는다고 했다. 자르기에 얼마나 견디는지는 공식 수치가 없다 ⚠️ ([DeepMind 2023](https://deepmind.google/discover/blog/identifying-ai-generated-images-with-synthid/), 검색 요약만).
- **한국만 다른 이유(판단)**: 한국 「AI 기본법」 제31조가 생성형 AI 서비스 제공자에게 결과물 표시를 요구한다. 이 의무는 Google 같은 제공자에게 있고, 도구를 쓰는 우리에게 있지 않다(docs/14 §4.3 재인용).
- **우리에게 주는 뜻**: 내부 시안에는 보이는 워터마크가 오히려 좋다. 시안 폴더는 이미 「AI 시안 · 출시 금지」 도장을 찍는다(`tools/art/stylelab/generate.py`, `tests/ai-lab.test.ts`). **워터마크를 지우거나 가리는 손질은 하지 않는다.** 16:10으로 자를 때 구석의 표시가 잘릴 수 있으니, 도장이 그 역할을 이어받는다. 그림이 어쩌다 밖으로 새도 SynthID로 AI 출처가 드러난다는 점도 기억한다. "사람이 그렸다"고 말할 수 없는 그림이라는 뜻이다.

---

## 4. 약관과 법적 메모 (법률 자문 아님)

### 4.1 생성물의 소유와 상업 이용

- **Google 서비스 약관(2026-07-30 시행)**: "일부 서비스는 독창적인 콘텐츠를 생성하게 해 준다. **Google은 그 콘텐츠의 소유권을 주장하지 않는다.**" 금지 행위에는 "서비스의 AI 생성 콘텐츠로 머신러닝 모델이나 관련 AI 기술을 개발하는 것"이 들어 있다 ([Google 서비스 약관](https://policies.google.com/terms?hl=en)). 시안으로 우리 화풍 모델(LoRA 등)을 학습시키는 것은 이 조항에 걸린다.
- **"생성형 AI 추가 약관"은 2024-05-22부터 적용되지 않는다.** 별도 계약을 맺은 사업 파트너만 예외다. 그 내용은 서비스 약관과 금지 정책으로 옮겨졌다 ([생성형 AI 추가 약관](https://policies.google.com/terms/generative-ai?hl=en)). Gemini 앱에 붙는 서비스별 추가 정책은 **생성형 AI 금지 정책**뿐이다. Flow는 그 목록에 따로 없다 ([서비스별 약관 목록](https://policies.google.com/terms/service-specific?hl=en)).
- **같은 결과가 남에게도 나올 수 있다.** Gemini **API** 약관은 Google이 "같거나 비슷한 콘텐츠를 다른 사람에게도 생성할 수 있다"고 적는다(검색 요약만). 앱 약관에는 이 문장을 찾지 못했다 ⚠️. 어느 쪽이든 독점권은 없다고 보는 편이 안전하다.
- **⚠️ 상업 이용 경고**: Google 일본의 공식 Gemini note(2025-09-12)는 "광고를 포함한 상업 이용에 Nano Banana를 쓸 때는 Google Workspace with Gemini 또는 Vertex AI를 이용해 달라"고 적었다 ([note 원문](https://note.com/google_gemini/n/n1afcbf4d5275); [窓の杜 보도](https://forest.watch.impress.co.jp/docs/news/2048998.html)). 이것은 약관 조항이 아니라 안내문이다. 원조 Nano Banana 시절의 글이라 지금 모델에도 같은 뜻인지는 모른다. 약관은 "소비자"를 "개인적·비상업적 목적" 이용자로 정의하고, 그 밖의 이용자는 "사업자"로 보아 **면책(배상) 의무**를 더 지운다 ([Google 서비스 약관](https://policies.google.com/terms?hl=en)). 정리하면 이렇다.
  - **내부 화풍 시안(출시 안 함)**: 위험이 작다. 우리 계획이다.
  - **출시 그림·상점 자료에 쓰기**: 회사가 상업 목적으로 쓰는 것이다. 앱의 개인 구독보다 Workspace나 API 조건을 따르는 편이 맞다. 저작권 보호도 받지 못한다(아래).
- **저작권**: 미국과 한국 모두 순수 AI 출력을 저작물로 보지 않는다. 사람이 실질적으로 바꾼 부분만 보호된다(docs/14 §4.2 재인용). 시안은 누구 것도 아닌 자료로 다룬다.

### 4.2 금지 정책 중 우리와 닿는 것

[생성형 AI 금지 정책](https://policies.google.com/terms/generative-ai/use-policy?hl=en)(2024-12-17 개정)에서 우리 작업과 닿는 항목은 넷이다.
- **1.6 타인의 권리 침해 금지**(지식재산권 포함). 참고 그림의 권리를 확인해야 하는 근거다(§4.3).
- **2.3 안전 필터 우회 금지**. 원귀·저승·작두 장면이 막히면 표현을 바꾸되, 필터를 속이는 프롬프트를 쓰지 않는다.
- **3.3 폭력**, **3.4 성적 콘텐츠**. 우리 브리프는 이미 피·상처를 금지한다([docs/11 §4.3](../../11-card-art.md)).
- **4.5 속이려는 목적으로 생성물을 "오로지 사람이 만들었다"고 출처를 속이는 것 금지**. Steam 공시나 홍보 문구와 바로 이어지는 조항이다.
- 예외: "교육·기록·과학·예술적 고려"에 따라 예외를 둘 수 있다.

### 4.3 참고 그림을 올리는 일: 권리·공공누리·박물관

- **약관**: "콘텐츠를 올리거나 공유한다면 **그럴 권리가 있고 합법적인지** 확인하라." 올린 콘텐츠의 권리는 우리에게 남는다. 대신 Google은 서비스 운영·개선을 위한 전 세계적·무상 이용 허락을 받는다 ([Google 서비스 약관](https://policies.google.com/terms?hl=en)).
- **공공누리 제1유형**: 출처만 밝히면 **상업적 이용과 변형(2차적 저작물)이 모두 된다.** 온라인에서는 가능하면 출처 웹사이트로 가는 링크를 달아야 한다. 공공기관이 후원하는 것처럼 보이게 하면 안 되고, 저작인격권을 존중해야 한다. **조건을 어기면 이용 허락이 자동으로 끝난다** ([공공누리 제1유형](https://www.kogl.or.kr/info/licenseType1.do)).
- **국립중앙박물관**: 공공누리 표시를 확인한 뒤 쓰라고 한다. **제3유형(변경 금지)과 제2·4유형(비상업)**은 우리 용도에 맞지 않는다. 새로 생긴 **"AI 유형"**은 인공지능 학습용 데이터일 때만 출처를 생략할 수 있다. 조건은 셋이다. ① 원본과 같거나 실질적으로 비슷한 산출물이 나오지 않게 기술적 조치를 한다. ② 산출물이 원본을 직접 인용하면 출처를 표시한다. ③ 그것으로 만든 학습 데이터를 되팔지 않는다. 공공누리 표시가 없는 자료는 사전 협의가 필요하다 ([국립중앙박물관 저작권 정책](https://www.museum.go.kr/MUSEUM/contents/M3304000000.do)).
- **퍼블릭 도메인 원작**: 조선 민화나 무신도 원작은 저작권이 끝났어도, **박물관이 찍은 사진**에는 기관 조건이 붙는다. 그래서 공공누리 유형을 기준으로 삼는다(판단). 우리 브리프 규칙인 "실제 무신도·명도 도상을 본뜨지 않는다"와 "사진·실물·다른 작품을 따라 그리지 않는다"([docs/11 §4.2·4.3](../../11-card-art.md))도 함께 지킨다. 그래서 프롬프트에 "**참고 그림에서는 기법만 가져오고 인물·도상·구도는 베끼지 말라**"를 늘 넣는다(§8).
- **기록**: 참고 그림마다 기관, 작품명, URL, 공공누리 유형, 출처 표시 문구를 `docs/research/style-refs/`의 목록에 적는다. 이 작업은 사람이 하고, 이 조사에서는 그림을 내려받지 않았다.

### 4.4 개인정보: 무엇이 Google에 남나

- 활동 기록(Keep Activity)이 켜져 있으면 **대화 내용이 생성형 AI 학습에 쓰인다.** 일부 대화는 **사람 검토자가 보고, 검토된 대화는 최대 3년 보관된다.** 기록을 꺼도 약 2개월은 저장된다. **임시 채팅은 학습에 쓰이지 않는다.** Google은 "검토자가 보면 곤란한 기밀은 넣지 말라"고 적는다 ([Gemini 개인정보 허브, 2026-12-02 갱신](https://support.google.com/gemini/answer/13594961?hl=en)).
- **우리 자료의 민감도**: 카드 이름, 구도, 브리프는 미발표 게임 기획이다. 대단한 기밀은 아니지만 공개 전 자료다. 선택지는 둘이다.
  - (a) 탐색 단계에서는 **임시 채팅**을 쓴다. 대신 기록이 남지 않으니 결과를 바로 내려받는다.
  - (b) 기록을 켜고 skill을 쓰되, 공개되어도 괜찮은 수준의 문구만 넣는다.
  - Flow의 학습 사용 여부는 확인하지 못했다 ⚠️.
- **자동화 금지(권고)**: 브라우저 자동화로 앱을 대신 돌리지 않는다. 약관은 "기계가 읽는 지시를 어기는 자동화 접근"을 금지하고, 계정이 막힐 위험도 있다. 생성 버튼은 디자이너가 누른다.

---

## 5. Steam: 내부 시안만 쓸 때

**현재 문구.** Steamworks는 AI 항목이 "개발 효율"이 아니라 "**게임과 함께 출시되어 플레이어가 소비하는 콘텐츠**(그림, 소리, 서사, 현지화 등)"를 다룬다고 적는다. 사전 생성 AI는 "출시되고 플레이어가 소비하는, 개발 중 AI 도구의 도움으로 만든 모든 콘텐츠"다. 개발자는 불법·침해 콘텐츠가 없고 게임이 마케팅 자료와 일치한다고 약속한다 ([Steamworks: Content Survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)).

**2026-01 개편.** 범주는 "게임용 콘텐츠를 AI로 생성"과 "플레이 중 AI 생성" 두 가지가 되었다. 코드 도우미 같은 **"AI 기반 도구"는 공시하지 않아도 된다** ([Game Developer 2026-01-16](https://www.gamedeveloper.com/business/valve-tweaks-and-clarifies-ai-disclosure-rules-for-steam); [VGC 2026-01-17](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use)). 대상에는 "**상점 페이지 설명이나 마케팅 자료**"도 포함되고, 공시는 상점 페이지에 공개된다 ([Notebookcheck 2026-01-17](https://www.notebookcheck.net/Steam-updates-AI-disclosure-form-requiring-developers-to-report-visible-and-in-game-AI-but-not-background-tools.1206103.0.html)). 2026년 하반기의 추가 변경은 찾지 못했다(검색 요약만).

**컨셉 아트.** Steamworks 문구는 컨셉 아트를 따로 언급하지 않는다. 제3자 해설은 "출시 전에 완전히 대체되는 컨셉·무드보드·임시 그림은 소비되지 않으므로 대상이 아니다"라고 본다 ⚠️ ([finalboss.io](https://finalboss.io/valve-s-2026-ai-disclosure-update-actionable-guide), 검색 요약만). PC Gamer도 "공개할 생각이 없던 컨셉 아트에 생성형 채우기를 썼다면?"이라는 회색 지대를 짚었다 ⚠️ ([PC Gamer](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/), 본문을 열지 못해 검색 요약만).

**우리 경우의 판단:**

| 쓰임 | 공시 | 근거 |
|---|---|---|
| AI 시안을 **내부 화풍 비교**에만 쓰고, 작가가 **코드 스케치 + 화풍 지침서**로 처음부터 그린다. 출시물에 AI 픽셀이 없다 | 대상 아님 (판단) | "출시되어 소비되는 콘텐츠"가 아니다 |
| 작가가 AI 시안을 **밑그림 삼아 따라 그리거나 덧칠**한다 | 회색 지대. 공시하거나 피한다 | AI의 도움으로 만든, 출시되는 콘텐츠로 볼 여지가 있다. 국내 해설도 "애매하면 공시"를 권한다(docs/14 §4.1 재인용) |
| AI 시안을 **상점 페이지, 트레일러, 데브로그, SNS, 크라우드펀딩**에 쓴다 | **대상** | 마케팅 자료가 포함된다 |
| 코드를 AI로 짰다 | 대상 아님 | "AI 기반 도구" 면제 |

**함께 볼 것:**
- **퍼블리셔·시상식**: Hooded Horse는 "과정 어디에도" 생성형 AI를 쓰지 말라고 하고, Indie Game Awards는 생성형 AI로 개발한 게임을 뺀다(docs/14 §4.1 재인용). **내부 시안조차 결격이 될 수 있다.** 이 길을 노린다면 이 문서의 작업을 하지 않는다(docs/14 결정점 D0).
- **출처 장부**: 게임에 들어가는 래스터 그림은 모두 사람 출처 장부(`data/art/provenance.json`)에 있어야 한다는 시험이 이미 있다(`tests/ai-lab.test.ts`). 작가 납품물에 **레이어 파일과 타임랩스**를 받아 두면 "AI 아니냐"는 의심에 답할 수 있다(docs/14 §4.2).
- **정직한 문장**: "코드는 AI의 도움을 받았고, 그림은 사람이 그렸다. 화풍을 정할 때 AI 시안을 내부 참고로 봤다." 마지막 문장을 넣을지는 공시 의무가 아니라 **선택**이다(판단). 넣으면 의심받을 여지가 줄어든다.

---

## 6. 일관성 기법 (보고된 것)

| 기법 | 내용 | 출처 |
|---|---|---|
| **역할을 정한 여러 장 참고** | "Image 1 = 구도 스케치, Images 2–4 = 화풍"처럼 번호마다 할 일을 적는다 | [요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/) · [Google Cloud 안내](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) |
| **스케치는 구조로** | "첨부한 스케치를 구조로, 견본을 질감으로". 스케치를 덜 따르게 하려면 "영감만 받으라"고 쓴다. 우리는 반대로 "배치·자세·방향은 지키고 선의 모양은 버리라"고 쓴다 | 같은 곳 |
| **인물 설정화** | 대표 그림 한 장 → 3/4 왼쪽·오른쪽 등 각도별로 후보 3~5장 → 가장 닮은 것을 모아 설정화를 만든다. 프롬프트에서는 "Image 1"로 부른다. 설정화에 없는 각도(정측면 등)는 일관성이 떨어진다 | [laozhang](https://blog.laozhang.ai/en/posts/nano-banana-pro-face-consistency-guide) ⚠️ 제3자 |
| **이름 붙이기** | 인물·물체마다 고유 이름을 주고 프롬프트에서 그 이름을 쓴다 | [DeepMind 프롬프트 안내](https://deepmind.google/models/gemini-image/prompt-guide/) |
| **고정 블록 + 바뀌는 블록** | 화풍·정체 블록은 글자 하나 바꾸지 않고, 장면 블록만 바꾼다. skill에 넣으면 저절로 지켜진다 | [laozhang](https://blog.laozhang.ai/en/posts/nano-banana-pro-face-consistency-guide) ⚠️ |
| **한 번에 한 가지만 고치기** | "나머지는 그대로, X만 바꿔라" | [Google Cloud 안내](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) |
| **Flow 캐릭터·재료** | 그림 1~2장을 캐릭터로 묶어 `@이름`으로 부른다. 화풍 참고도 자산으로 올려 `@ref-minhwa-01`처럼 부른다 | [Flow 도움말](https://support.google.com/flow/answer/16729550?hl=en) |
| **Pro로 다시 그리기** | 고른 안만 "Redo with Pro"로 세부를 올린다. 한도를 아끼는 방법이다 | [도움말](https://support.google.com/gemini/answer/14286560?hl=en) |

**알려진 실패 유형**

- **화풍 흔들림**: 한 채팅이 길어지면 앞선 그림들이 맥락으로 섞인다(판단). **카드 묶음(영웅 1명 × 화풍 1개)마다 새 채팅**을 연다. 모델이 **사실풍으로 끌려가는** 경향도 보고되었다 ([minimaxir 2025-12-22](https://minimaxir.com/2025/12/nano-banana-pro/)). 그래서 "flat, no cast shadows, no photographic lighting"을 늘 넣는다.
- **참고를 무시함**: 참고 그림을 17장까지 넣어도 원하는 모습이 안 나온 사례가 있다 ([minimaxir](https://minimaxir.com/2025/12/nano-banana-pro/)). 참고는 많이 넣는 것보다 잘 고르는 것이 중요하다.
- **글자 흔적**: 작은 글자와 철자가 틀린다고 Google도 인정한다 ([요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)). 우리 그림은 **글자 금지**인데도 부적·경문·깃발에 가짜 한자나 범자가 끼기 쉽다(판단). 브리프 규칙(획은 가상, 실제 부적 문자 금지)을 프롬프트에 명시한다.
- **얼굴·인물**: 편집을 거듭하면 인물 일관성이 흔들린다 ([요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)). 한 벤치마크는 세 장면 인물 일관성에서 Nano Banana Pro에 5점 만점에 3.89점을 주었다 ⚠️ ([img.ly](https://img.ly/ai-benchmarks/findings/consistency.md), 검색 요약만). 신령은 **얼굴 없이** 그리는 것이 우리 규칙이라, 이 규칙이 오히려 실패를 줄인다.
- **한국 문화 고증**:
  - 생성 모델은 한복을 중국·일본 옷과 섞고, 배경 건축도 중국풍으로 그리는 경향이 보고되었다 ⚠️ ([CuRe, arXiv 2506.08071](https://arxiv.org/pdf/2506.08071); [AAAI IASEAI 문화 편향 평가](https://ojs.aaai.org/index.php/IASEAI/article/view/43063), 검색 요약만).
  - Adobe 생성 AI는 "한복"을 검색하면 일본풍 옷을 보여 줘 항의를 받았다 ⚠️ ([아시아경제 2025-09-04](https://www.asiae.co.kr/en/article/2025090410535234830), 검색 요약만).
  - Google도 "문화적 뉘앙스를 놓칠 수 있다"고 적는다 ([요령 7가지](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)).
  - 우리가 특히 볼 것(판단, [docs/11 §4.3·§5](../../11-card-art.md) 기준): 차사의 **적갈색 벙거지**(검은 갓·두루마기로 바뀌기 쉽다), 법사의 **유건**(도사 모자나 음양사 복장으로 바뀌기 쉽다), 금줄이 일본 시메나와로 바뀌는 것, 사찰·전각이 중국풍이 되는 것, 오방색 남용, 실제 무신도 도상 복제.
- **비율 무시**: 프롬프트의 비율이 무시되고 1:1로 나온 보고가 옛 모델에 있었다 ⚠️. 결과마다 크기를 확인한다(Claude 스크립트로 자동 확인, §9).
- **안전 필터**: 원귀, 작두, 저승 장면이 막힐 수 있다(판단). Flow에서는 막힌 생성을 한도에 세지 않는다.

---

## 7. 우리 작업 흐름 (단계별)

**사전 결정**: docs/14의 **D0**(시상식·퍼블리셔 기준 때문에 AI 시안을 아예 건너뛸지)를 먼저 확인한다. 건너뛰지 않는다는 전제로 아래를 진행한다.

**단계 1. 화풍 참고 모으기** (사람, 1~2일)
1. 화풍 후보 6개(`tools/art/stylelab/lab.json`의 minhwa·ink·shadow·paper·damchae·cardrule)마다 **공공누리 제1유형 또는 제0유형**이나 퍼블릭 도메인 그림 **5~8장**을 고른다. e뮤지엄 같은 곳에서 작품별 표시를 확인한다.
2. 화풍마다 **최종 참고 3~4장**을 남긴다. 같은 화풍 안에서는 선 굵기, 채색 방식, 종이 질감이 서로 비슷한 것을 고른다. 섞여 있으면 결과도 섞인다.
3. 목록에 적는다: `ref-<화풍>-<NN>`, 기관, 작품명, URL, 공공누리 유형, 출처 표시 문구. 그림 파일은 디자이너의 Drive에 두고 저장소에 올리지 않는다(권리 표시 관리, 저장소 용량).

**단계 2. 도구 준비와 첫날 시험** (1시간)
1. 앱에서 모델을 **Flash나 Pro**로 둔다. Flash-Lite는 쓰지 않는다. Flow에서는 프로젝트 「저승굿 화풍」을 만들고, 화풍별로 컬렉션을 만든다.
2. §8의 skill을 만든다(`/저승굿화풍`). 시험 세 가지:
   - ① skill로 부르면 그림이 바로 생성되는가, 프롬프트만 나오는가
   - ② skill에 넣은 참고 이미지가 그림에 반영되는가
   - ③ 프롬프트에 "16:9"를 적으면 결과가 16:9로 나오는가
3. 앱의 내려받기 크기(1K/2K)를 확인한다. Flow의 재료 최대 장수도 확인한다.

**단계 3. 화풍 탐색** (3~5일, 하루 20~40장)
1. 대상은 이미 정해 둔 8개다(`lab.json`의 `targets`). 카드 6장(근경·중경·원경·사물 근접·상징·합기)과 인물 설정화 2장(만신, 보스 뱃사공)이다. 입력 스케치는 `docs/design/ai-lab/_input/*.png`에 있다(`node --import tsx tools/art/stylelab/prepare.mjs`로 다시 만든다).
2. 대상 하나 × 화풍 하나마다 **새 채팅**을 연다. 첨부 순서는 **스케치(1) → 화풍 참고(2~4)**다. `/저승굿화풍` 뒤에 카드 id와 브리프를 붙인다. 2~3안을 뽑는다.
3. 가장 나은 안을 1~2번 고친다(한 번에 한 가지). 고른 안만 **Redo with Pro**로 다시 그린다.
4. 내려받아 §9의 규칙대로 이름을 붙여 올린다. 대략 8 대상 × 6 화풍 × 2~3안 ≈ **100~150장**이다.
5. Claude가 갤러리를 만들고 비평을 붙인다. 사람이 **화풍 1~2개**를 고른다(docs/14 §6의 결정점).

**단계 4. 화풍 지침서 고정** (반나절)
- 고른 화풍의 참고 3~4장과 영어 화풍 블록을 확정한다. 블록은 skill의 `STYLE` 칸에 넣는다.
- **영웅 8명의 인물 설정화**(3:4, 정면·3/4·측면)를 같은 화풍으로 뽑는다. Flow에서는 영웅마다 **캐릭터**로 묶는다(`@manshin` 등).
- 지침서를 작가용 문서로도 만든다. 글로 쓴 규칙 + 사람이 고른 옛 그림 참고를 담는다. **AI 시안은 작가 납품 기준이 아니라 "방향"으로만 첨부할지, 아예 빼고 줄지를 여기서 정한다**(§5, §10).

**단계 5. 묶음 시험** (1~2일)
- 영웅 한 명(30장)을 **Flow**에서 뽑는다. 첨부는 스케치 + 캐릭터(@영웅) + 화풍 참고(@ref…)이고, 비율은 16:9, 출력은 2장이다. 실패 유형(§6)을 태그로 모은다.
- 묶음 안에서 화풍이 흔들리는 정도를 Claude가 밀착 인화로 비평한다. 일관성이 쓸 만하면 단계 6으로 가고, 아니면 단계 4로 돌아간다.

**단계 6. (선택) 넓히기** (하루 20~50장, Flow)
- 314장 전부를 AI로 뽑을 필요는 없다. 작가에게 넘길 **"화풍 방향 샘플"은 영웅당 5~8장**이면 충분하다(판단). 나머지는 코드 스케치와 브리프로 작업한다.

**단계 7. 작가에게 넘기기**
- 작가는 [docs/11 §6](../../11-card-art.md)의 순서대로 그린다. 밀착 인화와 브리프, **화풍 지침서**를 기준으로 삼는다. AI 시안을 받았다면 **밑그림이나 대지로 쓰지 않는다**는 조항을 계약에 넣는다(§5).

---

## 8. skill(옛 Gem) 지시문 초안 — 「저승굿 화풍 시안」

> 참고 그림을 고른 뒤 `{{…}}` 칸을 채워 다듬는다. 화풍 문장은 지금 `lab.json`의 문장을 그대로 출발점으로 쓴다. 그림 모델용 문장은 영어로 둔다. 화풍 어휘가 영어일 때 덜 흔들린다는 것이 지금까지 생성기의 전제다 ⚠️ (검증 안 됨).

**이름**: `저승굿화풍` · **부르기**: `/저승굿화풍`

```text
너는 「저승굿」(한국 무속·저승 설화 덱빌딩 로그라이크)의 카드 삽화 "화풍 시안"을 만드는 조수다.
결과는 내부 검토용 시안이고 게임에 실리지 않는다.

[입력 — 사용자가 이 순서로 붙인다]
- 1번 이미지: 구도 스케치. 한지 바탕에 먹선으로 코드가 그린 그림이다. 배치의 약속이다.
- 2~4번 이미지: 화풍 참고. 옛 그림 사진이다. 기법만 가져온다.
- (선택) 마지막 이미지: 인물 설정화.
- 글: 카드 id, 비율(card=16:9, character=3:4), 브리프(subject·action·composition·costume·props·mood·avoid).
- 이미지 수나 순서가 다르면 그리기 전에 한 줄로 확인한다.

[그릴 때 — 아래 영어 블록을 그대로 쓰고 {SCENE}만 브리프로 채운다]
Repaint IMAGE 1 (a rough layout sketch) as a finished illustration.
From IMAGE 1 keep only the placement, pose, facing direction, scale and framing of every figure and object.
Redraw everything by hand; do not keep the sketch's flat vector look, colours or line shapes.
From IMAGES 2-4 take only the painting technique: brushwork, line weight, colouring method,
paper texture and palette. Do not copy their figures, deities, faces, patterns, inscriptions,
seals, buildings or composition.
STYLE: {{화풍 블록 — 예: Korean folk painting (minhwa) idiom, flat opaque mineral pigments on aged
hanji paper, fine dark ink outlines of even weight, frontal hieratic figures with small rosy cheek dots,
no cast shadows, no gradients, no photographic lighting ...}}
SCENE: {SCENE}
Heroes face right. Ghosts are grieving souls drawn as hanji paper cut-out figures (neokjeon) with
hollow eyes, pitiable rather than demonic. Spirits appear only as light, empty space or garment
silhouettes, never as faces.
Korean Joseon-era folk dress, ritual objects and architecture only - not Chinese, not Japanese.
No text, letters, numbers, signatures, seals, talisman script or watermarks drawn into the image.
No frame or border. No blood, wounds or gore.
Aspect ratio {ASPECT}. Keep the important content inside the central 80% of the frame.

[영웅 열쇠 — 브리프의 costume 칸이 비면 이것을 쓴다]
- 만신: 쪽진 머리+붉은 띠, 홍철릭, 펼친 부채·방울
- 잽이: 패랭이, 허리에 가로로 멘 장구
- 포수: 털모자, 비스듬히 멘 화승총, 허리 화약통
- 작두박수: 전립+상모, 흰 도포+어두운 전복, 신칼
- 승려: 민머리, 사선 가사, 긴 육환장, 염주
- 법사: 유건, 앞에 든 경문 두루마리 (중국 도사 모자·일본 음양사 복장 금지)
- 탈꾼: 큰 탈(실제 지역 탈을 본뜨지 않음), 한삼
- 차사: 적갈색 벙거지+붉은 술, 군졸 조끼 (검은 갓·검은 두루마기 금지)

[그린 뒤]
- 세 줄로 스스로 점검한다: ① 1번 구도와 같은가 ② 2~4번 기법과 같은가 ③ 금지 사항(글자·피·실제 도상·중국/일본풍)을 어겼는가.
- 사용자가 "고쳐"라고 하면 바꿀 것 한 가지만 바꾸고 나머지는 그대로 둔다고 명시해서 다시 그린다.
- 이미지를 직접 만들 수 없는 상황이면, 위 영어 블록을 채운 최종 프롬프트만 코드 블록으로 내놓는다.
```

**함께 쓰는 짧은 편집 문장** (그림을 받은 뒤):
- `Keep the composition, figures and colours exactly the same. Change only: <한 가지>.`
- `Match the brushwork and paper texture of IMAGE 2 more closely. Keep everything else unchanged.`
- `Remove all text-like marks from the flags and scrolls; replace them with abstract brush strokes.`

**인물 설정화 문장** (3:4):
`Character reference sheet of {영웅}: front, three-quarter and side views, full body, plain hanji background, identical costume and proportions in all three views, in the STYLE above. No labels or text.`

---

## 9. Claude가 이 손작업을 돕는 법

Claude는 Gemini 앱에 로그인하지도, 생성 버튼을 누르지도 않는다(§4.4). **앞뒤의 준비와 정리**를 맡는다.

**① 카드별 프롬프트 묶음.**
- `data/art/cards.json`(314장 브리프)과 `lab.json`(공통 문장·금지 문장·화풍 블록)으로 **영웅 묶음마다 한 페이지**를 만든다.
- 카드마다 들어갈 것: 첨부할 파일 목록(스케치 경로, `@ref-…`, `@영웅`), 붙여 넣을 SCENE 문단(영어로 옮긴 subject·action·composition·props·avoid), 비율, 체크 칸.
- 형식은 복사 단추가 있는 HTML 아티팩트나 Markdown이다. 디자이너가 폰에서도 열 수 있다. 스크립트 예: `tools/art/stylelab/promptpack.mjs`. 아직 없다. 다음 작업으로 제안한다.
- 카드마다 스케치 PNG도 함께 만든다. `prepare.mjs`를 314장 전체로 넓히면 된다.

**② skill 지시문.** §8 초안이다. 참고 그림이 정해지면 Claude가 STYLE 칸을 채우고, 시험 결과(§7 단계 2)에 맞춰 고친다.

**③ 이름 규칙과 폴더.**
- 받은 그대로 올리는 곳: `docs/design/ai-lab/_inbox/` (원본, 이름 자유)
- 정리된 것: `docs/design/ai-lab/<화풍>/<카드id>__<도구>-<모델>__v<NN>.jpg`
  - 예: `minhwa/posu.jojun__app-nb21__v01.jpg`, `ink/manshin.gongsu__flow-nbpro__v03.jpg`
  - 도구: `app`(Gemini 앱) · `flow` / 모델: `nb2` · `nb21` · `nbpro`
  - 지금 manifest의 규칙(`shadow/c-medium__flash__v1.jpg`)과 같은 틀이다.
- 화풍 참고: `ref-<화풍>-<NN>`
- 프롬프트 판: `p-<화풍>-<YYMMDD>`. skill을 고칠 때마다 판을 올린다.

**④ 추적표.** 지금 `docs/design/ai-lab/manifest.json`의 항목(file·target·card·style·model·role·variant·date·ok·reason)에 칸 몇 개를 더한다.

| 칸 | 값 |
|---|---|
| `source` | `manual-app` / `manual-flow` |
| `refs` | 화풍 참고 id 목록 |
| `prompt` | 프롬프트 판 |
| `verdict` | `keep` / `maybe` / `drop` |
| `issues` | `drift` · `text` · `face` · `culture` · `composition` · `aspect` · `realism` |
| `note` | 한 줄 메모 |

디자이너는 파일만 올리고, Claude가 이름과 크기로 칸을 채운다. 판정은 갤러리에서 고른다. Flow를 쓰면 Takeout 내보내기의 프롬프트·모델·비율 기록으로 칸을 맞출 수 있다 ([Flow 데이터 내려받기](https://support.google.com/flow/answer/17571126?hl=en)).

**⑤ 올리기와 갤러리.**
1. 디자이너가 `_inbox/`에 올린다. 커밋해서 올리거나, Claude 세션에 끌어 넣는다.
2. Claude가 정리 스크립트를 돌린다. 이 스크립트도 아직 없다. 다음 작업으로 제안한다.
   - 크기와 비율 확인 → 16:9면 좌우 5%씩 잘라 16:10
   - 긴 변 1280px JPG로 줄이기. 2K 원본은 Drive에 두고 저장소에는 넣지 않는다. 50장이면 수십 MB라 저장소가 무거워진다.
   - 「AI 시안 · 출시 금지」 도장
   - 이름 바꾸기, manifest 기록
3. `python3 tools/art/stylelab/gallery.py`로 갤러리를 다시 만든다.
- 격리 시험(`tests/ai-lab.test.ts`)이 게임 코드가 이 폴더를 가리키지 못하게 막는다.

**⑥ 이미지 비평.**
- Claude Code는 PNG·JPEG·GIF·WebP를 **눈으로 본다.** 끌어 넣기, 붙여 넣기, 경로 지정으로 전달하면 된다. 큰 그림은 줄여서 보므로, 세부를 보려면 잘라서 보여 준다 ([Claude Code: 일반 작업 흐름](https://code.claude.com/docs/en/common-workflows); [도구 참조](https://code.claude.com/docs/en/tools-reference), 검색 요약만).
- 비평에서 할 수 있는 일:
  - **구도**: 입력 스케치와 결과를 나란히(또는 겹쳐) 놓은 비교판을 만들어 배치·방향을 확인한다
  - **화풍 일관성**: 한 화풍 묶음 전체의 밀착 인화로 흔들림을 본다
  - **규칙 측정**: 스크립트로 강조색 면적 비율(≤25%), 바탕색, 비율을 잰다
  - **읽힘**: 98×61px 흑백 축소판으로 시험한다([docs/11 §4.2](../../11-card-art.md))
  - **고증**: 브리프의 costume·props·avoid와 하나씩 대조한다
- 한계: Claude의 고증 판단은 **감수를 대신하지 못한다.** 무속 감수는 묶음마다 사람이 한다([docs/11 §6](../../11-card-art.md)). 아름다움의 최종 판단도 사람 몫이다.

**⑦ 처리량과 시간 (⚠️ 추정)**

| 단계 | 앱 | Flow |
|---|---|---|
| 첨부와 프롬프트 붙여 넣기 | 1~2분 (파일 3~5개를 끌어 넣기) | 0.5~1분 (`@`로 자산 다시 쓰기) |
| 생성 대기 | Nano Banana 2·2.1 약 5~20초, Pro 약 15~60초 | 같음, 여러 장을 동시에 |
| 고르기 + 편집 1회 | 1~3분 | 1~2분 |
| 내려받기·올리기 | 0.5~1분 (이름은 스크립트가 붙인다) | 0.5분 (묶어서 내려받기) |
| **최종 한 장당** | **약 3~6분** | **약 2~4분** |
| **하루 20장** | 1~2시간 | 40~80분 |
| **하루 50장** | 2.5~5시간. **앱 한도에 걸릴 수 있다** ⚠️ | 1.7~3.3시간. Pro 한도(NB Pro 100 / 2.1 1,000) 안 |

- 생성 시간 근거: 같은 프롬프트로 비교한 시험에서 1K 기준 Nano Banana 2가 약 13~19초, Pro가 약 27~33초였다(전달 지연 포함) ⚠️ ([Magic Hour](https://magichour.ai/blog/nano-banana-2-vs-nano-banana-pro-we-benchmarked-both-on-the-same-5-prompts), 검색 요약만). Pro 2K는 20초에서 1분 이상, 붐비는 시간에는 더 걸린다 ([minimaxir](https://minimaxir.com/2025/12/nano-banana-pro/)).
- 사람 시간이 대부분이다. **하루 20~50장은 Flow로 가능하고, 앱만으로는 한도 때문에 장담할 수 없다.** 탐색 단계(§7 단계 3)의 100~150장은 3~5일이면 된다.

---

## 10. 위험과 요령

**위험**
1. **한도가 예고 없이 바뀐다.** 앱은 장수를 공개하지 않고, Ultra 사용량이 줄었다는 보고도 있다 ⚠️. 대량 작업은 장수를 공개하는 Flow에 둔다.
2. **Gem 종료(12-17).** 이미 Gem을 만들어 두었다면 파일을 내려받고 skill로 옮겨졌는지 확인한다.
3. **상업 이용 문구가 모호하다**(§4.1). 시안을 출시물·홍보물로 옮기지 않는다는 원칙만 지키면 피할 수 있다.
4. **작가 오염.** AI 시안을 본 작가가 그것을 따라 그리면 Steam 회색 지대와 "AI 그림" 의심이 함께 온다. 한국 이용자의 반발은 카드·캐릭터 일러스트에서 가장 크다(docs/14 §3). 지침서는 **글과 사람이 고른 옛 그림**을 중심에 두고, AI 시안은 "이런 방향" 정도로만 쓴다. 아예 빼는 선택지도 있다.
5. **문화 고증 오류가 "참고"로 굳는 것.** 틀린 갓이나 중국풍 전각이 시안에서 자연스러워 보이면 지침서에 스며든다. 고증 태그(`culture`)가 붙은 그림은 갤러리에서 따로 표시한다.
6. **개인정보.** 기록을 켠 대화는 사람 검토와 학습에 쓰일 수 있다(§4.4).
7. **시안으로 화풍 모델을 학습시키지 않는다.** 약관 위반이다(§4.1).
8. **참고 그림의 권리.** 공공누리 유형을 작품마다 확인한다. 제3유형과 표시 없는 자료는 쓰지 않는다(§4.3).

**요령**
- 새 채팅 하나에 **대상 하나 × 화풍 하나**만 한다. 섞으면 흔들린다.
- 참고 그림은 **같은 화풍 안에서 서로 닮은 3~4장**만 넣는다. 많이 넣는다고 좋아지지 않는다.
- 스케치에는 "**구조만**", 참고에는 "**기법만**"이라고 역할을 못 박는다.
- 고친 판과 고친 이유는 manifest의 `note`에 남긴다. 같은 실수를 반복하지 않는다.
- Pro 다시 그리기는 **고른 안에만** 쓴다.
- 결과 크기를 늘 확인한다. 16:9인지, 1:1로 나왔는지.
- 워터마크를 지우지 않는다. 도장을 더한다.
- 하루 끝에 Claude에게 그날 묶음의 밀착 인화 비평을 받고, 다음 날 skill 문구를 고친다. 프롬프트 판을 올린다.

---

## 11. 남은 확인 (첫날 실기에서)

- [ ] skill에서 그림 생성이 바로 되는가 / skill의 참고 이미지가 그림에 반영되는가
- [ ] 앱 프롬프트의 "16:9"가 지켜지는가 / 내려받기 크기(1K·2K)
- [ ] Flow 재료(ingredients) 최대 장수, Flow "Tools"로 고정 프롬프트를 둘 수 있는가
- [ ] AI Pro 앱에서 하루 몇 장에 한도 안내가 뜨는가 (기록)
- [ ] 한국 계정의 보이는 워터마크 위치(16:10 자르기에서 잘리는가)
- [ ] 원귀·작두 장면에서 안전 필터가 어떻게 걸리는가
