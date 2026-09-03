# lecture-deck — HTML 강의안 제작 스킬

마크다운 한 파일로 **다크 'Obsidian' 스타일 HTML 강의안(슬라이드 데크)** 을 만드는 Claude Code·Codex 스킬입니다.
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
- **즉석 편집(`E`)** — 발표/검토 중 `E`를 누르면 현재 슬라이드를 그 자리에서 수정·삭제(위 라이브 미리보기·아래 편집창), `Cmd/Ctrl+S`로 `slides.md` 저장.
- **다이어그램·차트** — `::: bars`(막대 그래프)·`::: flow`(흐름도/파이프라인)을 마크다운으로. 의존성 0.
- **자가 점검 린터** — `lint.py` 로 출처 누락·내용 넘침·깨진 이미지·제목 누락을 강의 전 자동 점검.
- **PPTX/PDF 임포터** — `import_deck.py` 로 기존 발표자료를 `slides.md` 초안 + 이미지로 변환.
- **이미지 자리** — `@img` 점선 박스로 표시, 실제 사진은 사용자가 삽입.

## 🧩 포함된 것

| 구성 | 설명 |
|---|---|
| `skills/lecture-deck/SKILL.md` | Claude Code와 Codex가 따르는 제작 프로세스·스타일 규칙 |
| `skills/lecture-deck/MANUAL.md` | 사용자용 매뉴얼 |
| `skills/lecture-deck/template/` | 깨끗한 툴킷(엔진·빌드 스크립트·샘플) |

## 📦 설치 — 사용하는 도구를 골라 주세요

### A. Claude Code

Claude Code에서:

```
/plugin marketplace add Artisit-Insist/lecture-deck-plugin
/plugin install lecture-deck@lecture-deck-marketplace
```

### B. Codex

Codex 대화에서 아래처럼 입력하세요. Codex의 기본 `skill-installer`가 이 저장소의 스킬만 내려받아 설치합니다.

```
$skill-installer https://github.com/Artisit-Insist/lecture-deck-plugin/tree/main/skills/lecture-deck 를 설치해줘
```

설치 뒤에는 새 Codex 대화에서 `$lecture-deck`을 입력하거나, 아래 예시처럼 자연어로 요청하면 됩니다.

> `skill-installer`가 보이지 않으면 Codex를 최신 버전으로 업데이트한 뒤 다시 시도하세요.

### C. 수동 설치 (두 도구 공통)

자동 설치를 쓰지 않는 경우에는 아래처럼 스킬 폴더 하나만 복사합니다. Claude Code 사용자는 `~/.claude/skills/`, Codex 사용자는 `~/.codex/skills/`를 목적지로 사용하세요.

```bash
git clone https://github.com/Artisit-Insist/lecture-deck-plugin.git
cp -R lecture-deck-plugin/skills/lecture-deck ~/.codex/skills/lecture-deck
```

## 🚀 사용

설치 후 Claude Code 또는 Codex에서 자연어로:

- "이 개요로 강의안 만들어줘" (+ 주제·목차·시간·대상)
- "강사 노트도 만들어서 발표자 노트로 넣어줘"
- "PDF로 뽑아줘" / "읽기용 문서도 줘"
- "표지 강조색을 그린으로 바꿔줘"

발표는 `deck.html` 더블클릭. 단축키: 클릭/`←→` 넘기기 · `F` 전체화면 · `S` 노트 · `O` 한눈에 · `P` 인쇄 · `?` 도움말.

자세한 제작 프로세스는 [`skills/lecture-deck/template/PROCESS.md`](skills/lecture-deck/template/PROCESS.md), 사용 매뉴얼은 [`skills/lecture-deck/MANUAL.md`](skills/lecture-deck/MANUAL.md) 참고.

## 🛠 요구사항

- macOS/Linux/Windows (Python 3 — 빌드·PDF 스크립트용)
- 발표 자체는 브라우저만 있으면 됨(의존성 0, 오프라인 가능)
- PDF 자동 내보내기는 Chrome/Edge/Brave 중 하나

## 📄 라이선스

[MIT](LICENSE)
