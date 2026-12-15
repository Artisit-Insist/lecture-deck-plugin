"""툴킷 시험. 실행: python3 -m unittest discover tests   (외부 패키지 없음)"""
import json, os, shutil, subprocess, sys, tempfile, time, unittest
import urllib.error, urllib.request
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "skills" / "lecture-deck" / "template"
NOTES = "## MODULE 1 · 시작 — 강사 노트\n\n### 오늘의 목표\n\n🎯 핵심 목적: 시험\n"
SLIDES = ("<!-- title -->\n# 표지\n\n---\n\n<!-- section -->\n^ MODULE 1\n# 시작\n\n---\n\n"
          "## 오늘의 목표\n\n- 실행은 `build.py` 로\n- 둘째 줄\n")


class Toolkit(unittest.TestCase):
    def deck(self):
        base = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, base, ignore_errors=True)
        d = base / "강의안 시험"          # 한글 + 공백 경로
        shutil.copytree(TEMPLATE, d)
        (d / "slides.md").write_text(SLIDES, encoding="utf-8")
        (d / "강사노트.md").write_text(NOTES, encoding="utf-8")
        return d

    def run_py(self, d, *args, enc="cp949"):
        return subprocess.run([sys.executable, *args], cwd=d, capture_output=True,
                              env={**os.environ, "PYTHONIOENCODING": enc})

    def serve(self, d):
        p = subprocess.Popen([sys.executable, "-u", "serve.py"], cwd=d, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, encoding="utf-8",
                             env={**os.environ, "BROWSER": "true"})
        self.addCleanup(p.stdout.close)
        self.addCleanup(p.wait)
        self.addCleanup(p.kill)
        for line in p.stdout:
            if "http://localhost:" in line:
                port = line.split("localhost:")[1].split("/")[0]
                for _ in range(50):
                    try:
                        urllib.request.urlopen(f"http://127.0.0.1:{port}/__deck", timeout=1).close()
                        return int(port)
                    except OSError:
                        time.sleep(0.1)
        self.fail("편집 서버가 뜨지 않음")

    def post(self, port, path, body, **headers):
        req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", body, headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status, json.load(r)
        except urllib.error.HTTPError as e:
            with e:
                return e.code, None

    def test_scripts_on_korean_windows_encoding(self):
        d = self.deck()
        for script in ("inject_notes.py", "build.py", "lint.py", "make_handout.py"):
            r = self.run_py(d, script)
            self.assertEqual(r.returncode, 0, (script, r.stderr.decode("utf-8", "replace")))
        self.assertIn("핵심 목적", (d / "deck.html").read_text(encoding="utf-8"))

    def test_engine_has_no_hidden_characters(self):
        self.assertNotIn(b"\0", (TEMPLATE / "engine.js").read_bytes())

    def test_save_rebuilds_and_upload_stays_in_assets(self):
        d = self.deck()
        port = self.serve(d)
        me = f"http://localhost:{port}"
        status, body = self.post(port, "/save", "# 새 제목 ✅".encode(), Origin=me)
        self.assertEqual((status, body["ok"]), (200, True))
        self.assertIn("새 제목", (d / "deck.html").read_text(encoding="utf-8"))
        _, body = self.post(port, "/upload", b"x", **{"X-Filename": "..%2F..%2F%EC%82%AC%EC%A7%84.png"})
        self.assertEqual(body["path"], "assets/사진.png")
        self.assertTrue((d / "assets" / "사진.png").exists())

    def test_other_websites_cannot_save(self):
        d = self.deck()
        port = self.serve(d)
        for headers in ({"Origin": "https://evil.example"}, {"Host": "evil.example"}):
            self.assertEqual(self.post(port, "/save", b"hacked", **headers)[0], 403)
        self.assertEqual((d / "slides.md").read_text(encoding="utf-8"), SLIDES)

    def test_two_decks_do_not_share_a_server(self):
        a, b = self.deck(), self.deck()
        pa, pb = self.serve(a), self.serve(b)
        self.assertNotEqual(pa, pb)
        self.post(pb, "/save", "# 나".encode())
        self.assertEqual((a / "slides.md").read_text(encoding="utf-8"), SLIDES)

    def test_pdf(self):
        d = self.deck()
        self.run_py(d, "build.py")
        r = self.run_py(d, "export_pdf.py", "--no-open")
        msg = r.stderr.decode("utf-8", "replace")
        if "찾지 못했습니다" in msg:
            self.skipTest("Chrome/Edge/Brave 없음")
        self.assertEqual(r.returncode, 0, msg)
        self.assertEqual((d / "dist" / "강의안.pdf").read_bytes()[:5], b"%PDF-")

    def test_windows_launchers(self):
        bats = list(TEMPLATE.glob("*.bat"))
        self.assertEqual({b.stem for b in bats}, {c.stem for c in TEMPLATE.glob("*.command")})
        for b in bats:
            raw = b.read_bytes()
            raw.decode("ascii")
            self.assertEqual(raw.count(b"\n"), raw.count(b"\r\n"), b.name)
        if os.name == "nt":
            d = self.deck()
            self.run_py(d, "build.py")
            subprocess.run([str(d / "PDF로 내보내기.bat")], cwd=d, stdin=subprocess.DEVNULL, timeout=180)
            self.assertTrue((d / "dist" / "강의안.pdf").exists())


    def test_blank_deck_is_current_build(self):
        # 스킬에 넣어 둔 빈 deck.html 이 엔진·디자인 변경을 따라가는지(빌드 결과와 같아야 함)
        import importlib.util
        spec = importlib.util.spec_from_file_location("build", TEMPLATE / "build.py")
        b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
        want = b.build((TEMPLATE / "_deck_template.html").read_text(encoding="utf-8"),
                       (TEMPLATE / "slides.md").read_text(encoding="utf-8"))
        self.assertEqual((TEMPLATE / "deck.html").read_text(encoding="utf-8"), want,
                         "template/deck.html 이 낡았습니다: template 에서 build.py 를 다시 실행하세요")

    def test_build_keeps_edits_saved_into_deck(self):
        d = self.deck()
        self.assertEqual(self.run_py(d, "build.py").returncode, 0)
        html = (d / "deck.html").read_text(encoding="utf-8")
        edited = "<!-- title -->\n# 브라우저에서 고친 제목\n\n- `a<\\/script>b`"
        html = html.split("<!-- FALLBACK_START -->")[0] + "<!-- FALLBACK_START -->\n" + edited + \
            "\n<!-- FALLBACK_END -->" + html.split("<!-- FALLBACK_END -->")[1]
        time.sleep(0.05)
        (d / "deck.html").write_text(html, encoding="utf-8")
        r = self.run_py(d, "build.py")
        self.assertEqual(r.returncode, 0, r.stderr.decode("utf-8", "replace"))
        md = (d / "slides.md").read_text(encoding="utf-8")
        self.assertIn("브라우저에서 고친 제목", md)
        self.assertIn("a</script>b", md)
        self.assertIn("오늘의 목표", (d / "slides.md.bak").read_text(encoding="utf-8"))
        # 그다음 slides.md 를 고치면 slides.md 가 이긴다
        time.sleep(0.05)
        (d / "slides.md").write_text("# 다시 slides.md 에서\n", encoding="utf-8")
        self.run_py(d, "build.py")
        self.assertIn("다시 slides.md 에서", (d / "deck.html").read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
