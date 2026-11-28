#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SDK_DIR="${1:?Usage: bash tools/run_selfplay_docker.sh SDK_DIR [REPORT_NAME]}"
SDK_DIR="$(cd "$SDK_DIR" && pwd)"
NAME="${2:-selfplay_latest}"
MAX_STEPS="${MAX_STEPS:-2000}"
DOCKER_PLATFORM="${DOCKER_PLATFORM:-linux/amd64}"
PYTHON="${PYTHON:-python3}"

if [[ ! "$NAME" =~ ^[a-zA-Z0-9_-]+$ ]]; then
  echo "Report name must contain only letters, digits, underscores, or hyphens" >&2
  exit 2
fi
if [[ ! -d "$SDK_DIR/cg" ]]; then
  echo "SDK_DIR must contain cg/" >&2
  exit 2
fi
WORK="$(mktemp -d "${TMPDIR:-/tmp}/pokemon_selfplay.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$WORK/reports" "$ROOT/reports"

docker run --rm --platform "$DOCKER_PLATFORM" \
  --user "$(id -u):$(id -g)" \
  -e PYTHONDONTWRITEBYTECODE=1 \
  -v "$ROOT:/work:ro" \
  -v "$SDK_DIR:/sdk:ro" \
  -v "$WORK/reports:/work/reports" \
  -w /work \
  python:3.11-slim \
  python tools/self_play.py --sdk /sdk --max-steps "$MAX_STEPS" --out "/work/reports/${NAME}.json"

cp "$WORK/reports/${NAME}.json" "$ROOT/reports/${NAME}.json"
"$PYTHON" "$ROOT/tools/render_selfplay_html.py" \
  "$ROOT/reports/${NAME}.json" \
  --out "$ROOT/reports/${NAME}.html" \
  --compact-json "$ROOT/reports/${NAME}_compact.json"
