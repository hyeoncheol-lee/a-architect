#!/usr/bin/env bash
# PlantUML 원본(.puml)을 PNG로 만든다. 결과: <출력 폴더>/<이름>.png
# 사용: support/plantuml/render.sh <입력.puml> [<출력 폴더>]   (출력 폴더 기본값: 입력 폴더의 png/)
set -e
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
[ -n "$JAVA_BIN" ] && [ -n "$PLANTUML_JAR" ] || source "$here/setup_plantuml.sh" >/dev/null
in="$1"; [ -f "$in" ] || { echo "입력 파일이 없습니다: $in"; exit 1; }
out="${2:-$(dirname "$in")/png}"; mkdir -p "$out"
# PLANTUML_LIMIT_SIZE: 긴 Sequence가 4096px에서 잘리지 않게 한다. -charset UTF-8: 한글 원본, -Dplantuml.include.path: style.puml을 !include로 찾게 한다
# Graphviz가 있으면 그것으로, 없으면 내장 엔진(smetana)으로 배치한다
if [ -n "$GRAPHVIZ_DOT" ]; then layout=(-graphvizdot "$GRAPHVIZ_DOT"); else layout=(-Playout=smetana); fi
"$JAVA_BIN" -Djava.awt.headless=true -DPLANTUML_LIMIT_SIZE=16384 -Dplantuml.include.path="$here" -jar "$PLANTUML_JAR" \
  "${layout[@]}" -charset UTF-8 -failfast2 -tpng -o "$(cd "$out" && pwd)" "$in"
echo "wrote $out/$(basename "${in%.*}").png"
