#!/usr/bin/env bash
# 변환 환경 준비: draw.io 공식 뷰어 스크립트를 받고, Chromium 경로 설정 파일을 만든다.
# 사용: source tools/setup_env.sh   (이후 convert.sh에 "$DRAWIO_VIEWER"를 넘긴다)
here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cache="$here/.cache"; mkdir -p "$cache"
if [ ! -s "$cache/viewer-static.min.js" ]; then
  curl -fsSL -o "$cache/viewer-static.min.js" \
    https://raw.githubusercontent.com/jgraph/drawio/dev/src/main/webapp/js/viewer-static.min.js
fi
chrome="${CHROME_PATH:-/opt/pw-browsers/chromium}"
if [ -e "$chrome" ]; then
  printf '{"executablePath":"%s","args":["--no-sandbox"]}\n' "$chrome" > "$cache/puppeteer.json"
  export PUPPETEER_CFG="$cache/puppeteer.json"
fi
export DRAWIO_VIEWER="$cache/viewer-static.min.js"
echo "DRAWIO_VIEWER=$DRAWIO_VIEWER PUPPETEER_CFG=${PUPPETEER_CFG:-}"
