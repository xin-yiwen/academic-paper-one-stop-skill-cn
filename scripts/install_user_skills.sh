#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$HOME/.agents/skills"
mkdir -p "$DEST"
cp -R "$ROOT/plugins/academic-paper-one-stop-plugin/skills/." "$DEST/"
echo "已安装到 $DEST。请重启 Codex。"
