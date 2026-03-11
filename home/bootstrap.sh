#!/usr/bin/env bash
set -euo pipefail

# JetBrains Mono Nerd Font
# On Arch this is installed via pacman (ttf-jetbrains-mono-nerd).
# On other distros no Nerd Font package exists — download from GitHub releases instead.
if ! fc-list | grep -qi "JetBrainsMono"; then
  font_dir="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/JetBrainsMono"
  mkdir -p "$font_dir"
  echo "Installing JetBrains Mono Nerd Font..."
  curl -fsSL \
    "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.tar.xz" \
    | tar -xJ -C "$font_dir" \
    || echo "Font download failed — install manually from github.com/ryanoasis/nerd-fonts"
  fc-cache -f "$font_dir" 2>/dev/null || true
fi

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
