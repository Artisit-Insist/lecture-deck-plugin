#!/bin/bash
# 강의안을 PDF로 내보내기 — 이 파일을 '더블클릭' 하세요. (윈도우는 같은 이름의 .bat)
# 결과: dist/강의안.pdf  (16:9 슬라이드, 한 장당 한 페이지)
cd "$(dirname "$0")"
python3 export_pdf.py
echo ""
read -n1 -p "  아무 키나 누르면 닫힙니다..."
