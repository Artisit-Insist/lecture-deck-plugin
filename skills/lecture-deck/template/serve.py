#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
serve.py — 강의안 '편집 서버'.

deck.html 을 localhost 로 띄워서, 발표/검토 중 E(즉석 편집)로 고친 내용을
'저장'하면 곧바로 slides.md 에 기록되고 build.py 로 deck.html 까지 다시 빌드되게 한다.

· file:// 더블클릭으로 열면 브라우저 보안 때문에 저장이 '다운로드'로만 된다.
  이 서버(localhost)로 열면 진짜로 slides.md 저장 + 재빌드까지 자동이다.

사용:
  python3 serve.py              # deck.html 열기 (기본)
  python3 serve.py editor.html  # 다른 페이지 열기
종료: 이 창에서 Ctrl+C (또는 창 닫기)
"""
import http.server, os, socketserver, subprocess, sys, json, webbrowser, urllib.request
from pathlib import Path

# 한글 윈도우(cp949)에서 이모지 출력이 오류로 끝나지 않게
for _s in (sys.stdout, sys.stderr):
    _s.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
PORTS = range(8000, 8010)


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(HERE), **k)

    def _send_json(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _local(self):
        # 다른 웹사이트가 이 서버로 저장을 보내거나 내용을 읽지 못하게 막는다
        port = self.server.server_address[1]
        hosts = {f"localhost:{port}", f"127.0.0.1:{port}"}
        origin = self.headers.get("Origin")
        return self.headers.get("Host") in hosts and (
            origin is None or origin in {f"http://{h}" for h in hosts})

    def do_GET(self):
        if not self._local():
            return self._send_json(403, {"ok": False, "error": "forbidden"})
        if self.path == "/__deck":   # 같은 강의안의 서버인지 확인용
            return self._send_json(200, {"root": str(HERE)})
        super().do_GET()

    def do_POST(self):
        if not self._local():
            return self._send_json(403, {"ok": False, "error": "forbidden"})
        path = self.path.rstrip("/")
        # 즉석 편집 저장: 본문(markdown)을 slides.md 로 쓰고 build.py 로 재빌드
        if path.endswith("/save"):
            n = int(self.headers.get("Content-Length", 0))
            md = self.rfile.read(n).decode("utf-8")
            (HERE / "slides.md").write_text(md, encoding="utf-8")
            try:
                subprocess.run([sys.executable, "build.py"], cwd=str(HERE),
                               check=True, capture_output=True)
                self._send_json(200, {"ok": True, "slides": md.count("\n---\n") + 1})
            except subprocess.CalledProcessError as e:
                self._send_json(500, {"ok": False,
                                      "error": (e.stderr or b"").decode("utf-8", "replace")[:400]})
            return
        # 이미지 업로드: 바이트를 assets/ 에 저장하고 상대경로 반환 (X-Filename 헤더)
        if path.endswith("/upload"):
            import re, urllib.parse
            n = int(self.headers.get("Content-Length", 0))
            data = self.rfile.read(n)
            raw = urllib.parse.unquote(self.headers.get("X-Filename", "image.png"))
            name = re.sub(r"[^0-9A-Za-z._\-가-힣]", "_", Path(raw).name) or "image.png"
            assets = HERE / "assets"
            assets.mkdir(exist_ok=True)
            target = assets / name
            if target.exists():
                stem, suf, k = target.stem, target.suffix, 1
                while (assets / f"{stem}_{k}{suf}").exists():
                    k += 1
                target = assets / f"{stem}_{k}{suf}"
            target.write_bytes(data)
            self._send_json(200, {"ok": True, "path": f"assets/{target.name}"})
            return
        self._send_json(404, {"ok": False, "error": "not found"})

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *a):
        pass


def _already_running(port):
    """그 포트에 '이 강의안'의 편집 서버가 떠 있는가. (다른 강의안이면 False)"""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/__deck", timeout=0.6) as r:
            return json.load(r).get("root") == str(HERE)
    except Exception:
        return False


def main():
    page = sys.argv[1] if len(sys.argv) > 1 else "deck.html"
    if page == "deck.html" and not (HERE / page).exists():
        subprocess.run([sys.executable, "build.py"], cwd=str(HERE), check=True)

    # 윈도우에서 이 옵션을 켜면 이미 쓰는 포트에도 겹쳐 열린다
    socketserver.ThreadingTCPServer.allow_reuse_address = os.name != "nt"
    httpd, port = None, None
    for p in PORTS:
        try:
            httpd = socketserver.ThreadingTCPServer(("127.0.0.1", p), Handler)
            port = p
            break
        except OSError:
            if _already_running(p):
                url = f"http://localhost:{p}/{page}"
                print(f"이미 실행 중인 편집 서버를 사용합니다 → {url}")
                webbrowser.open(url)
                return
    if httpd is None:
        print("사용 가능한 포트(8000~8009)가 없습니다.")
        return

    url = f"http://localhost:{port}/{page}"
    print("✏️  강의안 편집 서버 실행 중")
    print(f"    → {url}")
    print("    브라우저에서 E 로 슬라이드를 고치고 '저장(💾 / Cmd·Ctrl+S)' 하면")
    print("    slides.md 저장 + deck.html 재빌드까지 자동입니다.")
    print("    종료: 이 창에서 Ctrl+C (또는 창 닫기)")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n편집 서버를 종료합니다.")


if __name__ == "__main__":
    main()
