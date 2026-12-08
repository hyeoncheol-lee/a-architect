#!/usr/bin/env bash
# PlantUML 실행 환경 준비(관리자 권한·시스템 설치 없음).
#   - 휴대용 Java(Temurin JRE 21), plantuml.jar, Graphviz(Windows)를 support/plantuml/.cache/에 받는다(git에는 올리지 않음).
#   - 버전을 고정하고 SHA-256으로 확인한다. 이미 받았으면 다시 받지 않는다.
#   - 그림은 로컬에서만 만든다(PlantUML 공개 서버를 쓰지 않는다).
# 사용: source support/plantuml/setup_plantuml.sh   → JAVA_BIN, PLANTUML_JAR, GRAPHVIZ_DOT을 내보낸다.
set -e
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cache="$here/.cache"; mkdir -p "$cache"

PUML_VER=1.2026.10
PUML_SHA=e9bc9e6b2eb715e8c0c929f3dcb5fc1923be13f37599b09c293c66d354e88686
JRE_TAG='jdk-21.0.13.1%2B2'
JRE_VER=21.0.13.1_2
GV_VER=16.1.2
GV_SHA=0924501672e796e05d3b6dd402d518e352ed28e9329dc668f40ce52357aa9f4b

sha_ok() {  # $1 파일, $2 기대 해시
  local got
  if command -v sha256sum >/dev/null; then got=$(sha256sum "$1" | cut -d' ' -f1); else got=$(shasum -a 256 "$1" | cut -d' ' -f1); fi
  [ "$got" = "$2" ]
}

# 1) plantuml.jar
jar="$cache/plantuml-$PUML_VER.jar"
if [ ! -s "$jar" ] || ! sha_ok "$jar" "$PUML_SHA"; then
  echo "plantuml $PUML_VER 받는 중..."
  curl -fsSL -o "$jar" "https://github.com/plantuml/plantuml/releases/download/v$PUML_VER/plantuml-$PUML_VER.jar"
  sha_ok "$jar" "$PUML_SHA" || { echo "plantuml.jar 해시가 맞지 않습니다"; rm -f "$jar"; return 1 2>/dev/null || exit 1; }
fi

# 2) 휴대용 Java (OS·CPU에 맞는 묶음)
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) os=windows; ext=zip ;;
  Darwin) os=mac; ext=tar.gz ;;
  *) os=linux; ext=tar.gz ;;
esac
case "$(uname -m)" in arm64|aarch64) arch=aarch64 ;; *) arch=x64 ;; esac
jre_dir="$cache/jre-$JRE_VER-$os-$arch"
if [ ! -d "$jre_dir" ]; then
  name="OpenJDK21U-jre_${arch}_${os}_hotspot_${JRE_VER}.$ext"
  url="https://github.com/adoptium/temurin21-binaries/releases/download/$JRE_TAG/$name"
  echo "Java(Temurin JRE $JRE_VER, $os-$arch) 받는 중..."
  curl -fsSL -o "$cache/$name" "$url"
  want=$(curl -fsSL "$url.sha256.txt" | cut -d' ' -f1)
  sha_ok "$cache/$name" "$want" || { echo "JRE 해시가 맞지 않습니다"; rm -f "$cache/$name"; return 1 2>/dev/null || exit 1; }
  # 압축을 푼 폴더 이름을 바꾸지 않는다(Windows에서 백신 검사 중에는 이름 바꾸기가 막힌다)
  mkdir -p "$jre_dir"
  if [ "$ext" = zip ]; then unzip -q "$cache/$name" -d "$jre_dir"; else tar -xzf "$cache/$name" -C "$jre_dir"; fi
  rm -f "$cache/$name"
fi
JAVA_BIN=$(ls "$jre_dir"/*/bin/java "$jre_dir"/*/bin/java.exe "$jre_dir"/*/Contents/Home/bin/java 2>/dev/null | head -1)
[ -x "$JAVA_BIN" ] || { echo "java를 찾지 못했습니다: $jre_dir (폴더를 지우고 다시 실행하세요)"; return 1 2>/dev/null || exit 1; }

# 3) Graphviz(배치 엔진). Windows는 휴대용 묶음을 받고, 다른 OS는 설치된 dot을 쓴다(brew/apt install graphviz).
#    dot이 없으면 render.sh가 PlantUML 내장 엔진(smetana)으로 그린다. smetana는 ball/socket을 못 그리고 선이 상자를 지나간다.
GRAPHVIZ_DOT=""
if [ "$os" = windows ]; then
  gv_dir="$cache/graphviz-$GV_VER"
  if [ ! -d "$gv_dir" ]; then
    gname="windows_10_cmake_Release_Graphviz-$GV_VER-win64.zip"
    echo "Graphviz $GV_VER 받는 중..."
    # Graphviz는 PlantUML 구조도에만 필요하다(시퀀스는 필요 없음). 받지 못하면 경고만 하고 smetana로 넘어간다.
    if curl -fsSL -o "$cache/$gname" "https://gitlab.com/api/v4/projects/4207231/packages/generic/graphviz-releases/$GV_VER/$gname" \
       && sha_ok "$cache/$gname" "$GV_SHA"; then
      mkdir -p "$gv_dir" && unzip -q "$cache/$gname" -d "$gv_dir"
    else
      echo "경고: Graphviz를 받지 못했습니다(시퀀스는 영향 없음, 구조도는 smetana로 그림)"
    fi
    rm -f "$cache/$gname"
  fi
  GRAPHVIZ_DOT=$(ls "$gv_dir"/*/bin/dot.exe "$gv_dir"/bin/dot.exe 2>/dev/null | head -1)
elif command -v dot >/dev/null; then
  GRAPHVIZ_DOT=$(command -v dot)
fi

export JAVA_BIN PLANTUML_JAR="$jar" GRAPHVIZ_DOT
set +e
echo "JAVA_BIN=$JAVA_BIN"
echo "PLANTUML_JAR=$PLANTUML_JAR"
echo "GRAPHVIZ_DOT=${GRAPHVIZ_DOT:-(없음: smetana로 그림)}"
