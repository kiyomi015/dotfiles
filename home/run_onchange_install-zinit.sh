#!/usr/bin/env bash
set -euo pipefail

ZINIT_DIR="$HOME/.local/share/zinit/zinit.git"

if [ -d "$ZINIT_DIR" ]; then
  exit 0
fi

mkdir -p "$(dirname "$ZINIT_DIR")"

git clone https://github.com/zdharma-continuum/zinit.git "$ZINIT_DIR"
