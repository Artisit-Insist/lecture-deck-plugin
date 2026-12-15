#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
export_pdf.py — deck.html → dist/강의안.pdf (16:9, 한 장당 한 페이지). 맥·윈도우·리눅스 공용.

Chrome / Edge / Brave 중 하나가 필요하다. (윈도우는 Edge 가 기본 설치돼 있다)

사용: python3 export_pdf.py          (윈도우: py export_pdf.py)
"""
import os, shutil, subprocess, sys, tempfile, webbrowser
from pathlib import Path

# 한글 윈도우(cp949)에서 이모지 출력이 오류로 끝나지 않게
for _s in (sys.stdout, sys.stderr):
    _s.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
DECK = HERE / "deck.html"
OUT = HERE / "dist" / "강의안.pdf"
MANUAL = "브라우저에서 deck.html 을 열고 P(인쇄) → 'PDF로 저장' (가로, 배경 그래픽 켜기)"


def find_browser():
    if sys.platform == "darwin":
        paths = [f"/Applications/{n}.app/Contents/MacOS/{n}"
                 for n in ("Google Chrome", "Microsoft Edge", "Brave Browser", "Chromium")]
    elif os.name == "nt":
        roots = [os.environ.get(v) for v in ("ProgramFiles", "ProgramFiles(x86)", "LocalAppData")]
        paths = [os.path.join(r, t) for t in (r"Google\Chrome\Application\chrome.exe",
                                              r"Microsoft\Edge\Application\msedge.exe",
                                              r"BraveSoftware\Brave-Browser\Application\brave.exe")
                 for r in roots if r]
    else:
        paths = [shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser",
                                           "microsoft-edge", "brave-browser")]
    return next((p for p in paths if p and os.path.exists(p)), None)


def main():
    if not DECK.exists():
        sys.exit("deck.html 이 없습니다. 먼저 build.py 를 실행하세요.")
    browser = find_browser()
    if not browser:
        sys.exit(f"⚠ Chrome/Edge/Brave 를 찾지 못했습니다.\n→ {MANUAL}")
    OUT.parent.mkdir(exist_ok=True)
    try:
        OUT.unlink(missing_ok=True)   # 예전 PDF를 새 결과로 착각하지 않게
    except PermissionError:
        sys.exit("⚠ dist/강의안.pdf 가 열려 있습니다. 닫고 다시 실행하세요.")
    profile = tempfile.mkdtemp()      # 이미 켜져 있는 브라우저와 섞이지 않게
    try:
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-first-run",
                        f"--user-data-dir={profile}", "--no-pdf-header-footer",
                        "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={OUT}", DECK.as_uri()],
                       capture_output=True, timeout=120)
    except subprocess.TimeoutExpired:
        pass
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    if not OUT.exists():
        sys.exit(f"⚠ 변환 실패 → {MANUAL}")
    print(f"✅ 완료: {OUT}")
    if "--no-open" not in sys.argv:
        webbrowser.open(OUT.as_uri())


if __name__ == "__main__":
    main()
