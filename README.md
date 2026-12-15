# lecture-deck — HTML 강의안 제작 스킬

마크다운 한 파일로 **다크 'Obsidian' 스타일 HTML 강의안(슬라이드 데크)** 을 만드는 AI 에이전트용 스킬입니다. **맥·윈도우**에서 쓸 수 있습니다.
PPTX 대신 텍스트로 작성하고, AI 에이전트에게 말로 시켜 발표용 `deck.html`·PDF·강사 노트까지 한 세트로 뽑습니다.

> "이 개요로 강의안 만들어줘" 한마디면, 슬라이드를 작성하고 더블클릭으로 열리는 발표 파일까지 빌드합니다.

---

## 🎬 데모

![lecture-deck 데모](docs/demo.gif)

| 표지 | 콘텐츠 + 출처 표기 | 카드 호버·커서 글로우 |
|:---:|:---:|:---:|
| ![표지](docs/01-cover.png) | ![콘텐츠](docs/02-content.png) | ![카드](docs/03-cards.png) |

> 📂 실제 소스·빌드본은 [`examples/all-features`](examples/all-features) — `slides.md`(문법 예시)와 더블클릭용 `deck.html`.

---

## ✨ 특징

- **마크다운 → 발표 데크** — `slides.md` 한 파일이 원본. 디자인은 엔진이 입힘.
- **자립형 `deck.html`** — 더블클릭하면 서버·인터넷 없이 바로 열림(모든 내용 내장).
- **다크 Obsidian 스타일** — 차콜 배경 + 흰색 위계 + 강조 1색(3색 원칙), Pretendard·JetBrains Mono, 청록 글로우 라벨.
- **통계엔 출처 필수** — `@src` 로 슬라이드 하단에 출처 표기(없으면 '원본 확인 필요', 날조 금지).
- **강사 노트** — 슬라이드별 배경·멘트·예상질문·진행팁을 `???` 발표자 노트(S키)로.
- **산출물 한 세트** — 발표 `deck.html` · 16:9 인쇄 PDF · 읽기용 줄글 문서 · 강사 노트.
- **발표 인터랙션** — 마우스 클릭/우클릭·리모컨(PageUp/Down) 넘기기, 카드 호버 효과, 마우스 따라오는 글로우. 한/영 무관 단축키.
- **즉석 편집(`E`)** — 발표/검토 중 `E`를 누르면 현재 슬라이드를 그 자리에서 수정·삭제(위 라이브 미리보기·아래 편집창), `편집모드` 파일로 열면 저장과 동시에 `deck.html` 까지 자동 갱신.
- **다이어그램·차트** — `::: bars`(막대 그래프)·`::: flow`(흐름도/파이프라인)을 마크다운으로. 의존성 0.
- **자가 점검 린터** — `lint.py` 로 출처 누락·내용 넘침·깨진 이미지·제목 누락을 강의 전 자동 점검.
- **PPTX/PDF 임포터** — `import_deck.py` 로 기존 발표자료를 `slides.md` 초안 + 이미지로 변환.
- **이미지 자리** — `@img 4:3 설명` 점선 박스로 표시. 편집창의 🖼 버튼으로 실제 사진을 넣습니다.

## 🧩 포함된 것

| 구성 | 설명 |
|---|---|
| `skills/lecture-deck/SKILL.md` | AI 에이전트가 따르는 제작 프로세스·스타일 규칙 |
| `skills/lecture-deck/MANUAL.md` | 사용자용 매뉴얼 |
| `skills/lecture-deck/template/` | 깨끗한 툴킷(엔진·빌드 스크립트·샘플) |

## 📦 설치

저장소 주소: **`https://github.com/Artisit-Insist/lecture-deck-plugin`**

파이썬·Git 같은 다른 프로그램은 **필요 없습니다.** 강의안은 `deck.html` 파일 하나이고, 브라우저(Chrome·Edge)만 있으면 열고 고치고 PDF로 저장할 수 있습니다.

### 가장 쉬운 방법 — AI에게 붙여 넣기 (Claude Code · Codex 앱)

아래 문장을 **그대로 복사해** 대화창에 붙여 넣고 보냅니다. AI가 허락을 구하면 **허용**을 누릅니다.

```text
https://github.com/Artisit-Insist/lecture-deck-plugin 의 lecture-deck 스킬을 설치해줘.
파이썬이나 Git 같은 프로그램은 새로 설치하지 말고, 아래 ZIP을 내려받아 압축을 풀어서 너의 스킬 폴더에 넣어줘.
https://github.com/Artisit-Insist/lecture-deck-plugin/releases/latest/download/lecture-deck-claude.zip
끝나면 어디에 설치했는지, 새 대화를 열어야 하는지 알려줘.
```

설치가 끝나면 **새 대화**를 열고 "이 개요로 강의안 만들어줘"라고 요청합니다.

### 도구별 설치

| 쓰는 도구 | 설치 방법 |
|---|---|
| [Claude 앱](#claude-앱에-zip-올리기) (Cowork·Code 포함) | ZIP 업로드 |
| [Claude Cowork](#claude-cowork) | 화면에서 저장소 주소 입력 |
| [Claude Code](#claude-code) | 명령 2줄 |
| [Codex](#codex) | 명령 2줄 |
| [안티그래비티](#안티그래비티) | 명령 1줄 |
| [ChatGPT](#chatgpt) | ZIP 업로드 |
| [제미나이](#제미나이) | ZIP 업로드 |

### Claude 앱에 ZIP 올리기

1. **[lecture-deck-claude.zip](https://github.com/Artisit-Insist/lecture-deck-plugin/releases/latest/download/lecture-deck-claude.zip)** 을 내려받습니다. 압축은 풀지 않습니다.
2. Claude 데스크톱 앱 사이드바 **Customize → Skills**(또는 Plugins) → **Add → Upload skill** 에서 올립니다. 웹(claude.ai)에서도 같습니다.
3. 목록에서 **lecture-deck** 을 켭니다.

> 코드 실행(Code execution and file creation)이 켜져 있어야 합니다. 팀·기업 요금제는 관리자가 스킬 업로드를 허용해야 합니다.

### Claude Cowork

1. 사이드바 **Customize → Plugins → Add marketplace** 를 엽니다.
2. `https://github.com/Artisit-Insist/lecture-deck-plugin` 을 입력합니다.
3. 목록에 나온 **lecture-deck** 을 선택하고 **Install** 을 누릅니다.

### Claude Code

```
/plugin marketplace add Artisit-Insist/lecture-deck-plugin
/plugin install lecture-deck@lecture-deck-marketplace
```

### Codex

터미널에서:

```bash
codex plugin marketplace add Artisit-Insist/lecture-deck-plugin
codex plugin add lecture-deck@lecture-deck-marketplace
```

또는 Codex 대화에서 `$skill-installer https://github.com/Artisit-Insist/lecture-deck-plugin/tree/main/skills/lecture-deck 를 설치해줘` 라고 입력합니다. 설치 뒤에는 새 대화를 시작하세요.

### 안티그래비티

터미널에서:

```bash
agy plugin install https://github.com/Artisit-Insist/lecture-deck-plugin
```

### ChatGPT

1. **[lecture-deck-skill.zip](https://github.com/Artisit-Insist/lecture-deck-plugin/releases/latest/download/lecture-deck-skill.zip)** 을 내려받습니다. 압축은 풀지 않습니다.
2. **Plugins → Skills → Add → Upload from your computer** 에서 올립니다.

> OpenAI 안내상 개인 스킬은 Business·Enterprise·Healthcare·Edu 요금제가 대상이며, 기관 계정은 관리자 설정에 따라 막혀 있을 수 있습니다.

### 제미나이

1. 위 ChatGPT 항목의 ZIP 을 내려받습니다.
2. [gemini.google.com](https://gemini.google.com) 의 스킬 화면에서 **Create → Upload** 로 올립니다.
3. **Task** 에서 `@` 를 눌러 이 스킬을 고르고 요청합니다.

> Task 는 **개인 구글 계정**에서만 됩니다. 학교·회사 계정으로는 쓸 수 없습니다.

### 직접 복사

`skills/lecture-deck` 폴더를 통째로 복사해도 됩니다. Claude Code 는 `~/.claude/skills/`, Codex·안티그래비티는 `~/.agents/skills/` 에 넣습니다.

## 🚀 사용

설치 후 자연어로:

- "이 개요로 강의안 만들어줘" (+ 주제·목차·시간·대상)
- "강사 노트도 만들어서 발표자 노트로 넣어줘"
- "PDF로 뽑아줘" / "읽기용 문서도 줘"
- "표지 강조색을 그린으로 바꿔줘"

발표는 `deck.html` 더블클릭. 단축키: 클릭/`←→` 넘기기 · `F` 전체화면 · `S` 노트 · `O` 한눈에 · `P` 인쇄 · `?` 도움말.

- **고치기**: `E` → 아래 편집창에서 글 수정, 🖼 이미지로 사진 넣기 → **💾 저장**. 처음 한 번 저장 창에서 지금 연 `deck.html` 을 골라 덮어쓰면, 그다음부터는 💾만 누르면 됩니다.
- **PDF**: `P` → 인쇄 창에서 **PDF로 저장**.

자세한 제작 프로세스는 [`skills/lecture-deck/template/PROCESS.md`](skills/lecture-deck/template/PROCESS.md), 사용 매뉴얼은 [`skills/lecture-deck/MANUAL.md`](skills/lecture-deck/MANUAL.md) 참고.

## 🛠 요구사항

- 브라우저만 있으면 됨(Chrome·Edge 권장, 오프라인 가능). 만들기·고치기·PDF 모두 파이썬 없이 됩니다.
- 선택: Python 3 가 이미 있으면 자동 점검·강사 노트 주입·PDF 자동 저장·PPT/PDF 가져오기 도구를 씁니다(추가 패키지 없음).
- PDF 자동 내보내기는 Chrome/Edge/Brave 중 하나

## 📄 라이선스

[MIT](LICENSE)
