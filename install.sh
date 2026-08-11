#!/usr/bin/env bash
# 一键安装 sci-feasibility-report-skill 到 Codex skills 目录
set -euo pipefail

SKILL_NAME="feasibility-report"
DEST="${CODEX_HOME:-$HOME/.codex}/skills/$SKILL_NAME"

echo "[1/2] 创建目录: $DEST"
mkdir -p "$DEST"

echo "[2/2] 复制文件..."
cp -R SKILL.md agents assets references scripts "$DEST"/ 2>/dev/null || true

echo ""
echo "[OK] 已安装到 $DEST"
echo "请重启 Codex 或新开会话，skill 将自动生效。"
