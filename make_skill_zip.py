#!/usr/bin/env python3
"""ChatGPT·제미나이 업로드용 ZIP 을 만든다 → release/lecture-deck-skill.zip (깃허브 릴리스에 첨부).

두 서비스는 SKILL.md 가 ZIP 최상위에 있어야 한다. 제미나이는 지원하지 않는 확장자가
있으므로, 내 컴퓨터에서만 쓰는 더블클릭 실행 파일(.command/.bat)은 뺀다.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / "lecture-deck"
OUT = ROOT / "release" / "lecture-deck-skill.zip"
KEEP = {".md", ".py", ".js", ".css", ".html"}

OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(SKILL.rglob("*")):
        rel = p.relative_to(SKILL)
        built = rel.name == "deck.html" or "dist" in rel.parts or "__pycache__" in rel.parts
        if p.is_file() and p.suffix in KEEP and not built:
            z.write(p, rel.as_posix())
    names = z.namelist()
assert "SKILL.md" in names and "template/build.py" in names and len(names) <= 100, names
print(f"{OUT} ({len(names)} files)")
