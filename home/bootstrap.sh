#!/usr/bin/env bash
set -euo pipefail

# Neovim: sync LazyVim plugins if available
if command -v nvim >/dev/null 2>&1; then
  nvim --headless "+Lazy! sync" +qa >/dev/null 2>&1 || \
    nvim --headless "+Lazy sync" +qa >/dev/null 2>&1 || true
fi

# VS Code: install extensions from list if present
if command -v code >/dev/null 2>&1; then
  ext_file="$HOME/.config/Code/User/extensions.txt"
  if [ -f "$ext_file" ]; then
    while IFS= read -r ext; do
      [ -z "$ext" ] && continue
      case "$ext" in
        \#*) continue ;;
      esac
      code --install-extension "$ext" --force >/dev/null 2>&1 || true
    done < "$ext_file"
  fi
fi
