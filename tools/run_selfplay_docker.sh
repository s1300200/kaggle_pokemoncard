#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NAME="${1:-selfplay_latest}"
MAX_STEPS="${MAX_STEPS:-2000}"
WORK="$(mktemp -d /private/tmp/pokemon_selfplay.XXXXXX)"

mkdir -p "$WORK/pokemon-tcg-ai-battle" "$WORK/reports" "$ROOT/reports"
cp -R "$ROOT/pokemon-tcg-ai-battle/sample_submission" "$WORK/pokemon-tcg-ai-battle/"
cp -R "$ROOT/tools" "$WORK/tools"

docker run --rm --platform linux/arm64 \
  -v "$WORK:/work" \
  -w /work \
  python:3.11-slim \
  python tools/self_play.py --max-steps "$MAX_STEPS" --out "/work/reports/${NAME}.json"

cp "$WORK/reports/${NAME}.json" "$ROOT/reports/${NAME}.json"
python3 "$ROOT/tools/render_selfplay_html.py" \
  "$ROOT/reports/${NAME}.json" \
  --out "$ROOT/reports/${NAME}.html" \
  --compact-json "$ROOT/reports/${NAME}_compact.json"

echo "json=$ROOT/reports/${NAME}.json"
echo "html=$ROOT/reports/${NAME}.html"
