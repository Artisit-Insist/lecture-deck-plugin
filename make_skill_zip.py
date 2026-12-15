#!/usr/bin/env python3
"""업로드용 ZIP 두 개를 만든다 (깃허브 릴리스에 첨부).

· release/lecture-deck-skill.zip  — ChatGPT·제미나이: SKILL.md 가 ZIP 최상위
· release/lecture-deck-claude.zip — Claude 앱(Customize → Skills): lecture-deck/ 폴더가 최상위
제미나이는 지원하지 않는 확장자가 있으므로 더블클릭 실행 파일(.command/.bat)은 뺀다.
완성형 빈 강의안 template/deck.html 은 파이썬 없이 쓰는 데 필요하므로 넣는다.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / "lecture-deck"
OUT = ROOT / "release" / "lecture-deck-skill.zip"
KEEP = {".md", ".py", ".js", ".css", ".html"}

OUT.parent.mkdir(exist_ok=True)
for out, top in ((OUT, ""), (OUT.with_name("lecture-deck-claude.zip"), "lecture-deck/")):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(SKILL.rglob("*")):
            rel = p.relative_to(SKILL)
            built = "dist" in rel.parts or "__pycache__" in rel.parts or rel.name == "slides.md.bak"
            if p.is_file() and p.suffix in KEEP and not built:
                z.write(p, top + rel.as_posix())
        names = z.namelist()
    assert top + "SKILL.md" in names and top + "template/deck.html" in names and len(names) <= 100, names
    print(f"{out} ({len(names)} files)")
