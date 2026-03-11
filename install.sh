#!/usr/bin/env bash
set -euo pipefail

# Bootstrap script — installs uv, then uses uv to install ansible.
# Run this once on a fresh machine before `just bootstrap`.

# ── uv ────────────────────────────────────────────────────────────────────────
if command -v uv >/dev/null 2>&1; then
  echo "uv already installed: $(uv --version)"
else
  echo "Installing uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  # Make uv available for the rest of this script without a new shell
  export PATH="$HOME/.local/bin:$PATH"
fi

# ── ansible ───────────────────────────────────────────────────────────────────
if uv tool list 2>/dev/null | grep -q '^ansible '; then
  echo "ansible already installed: $(uvx ansible-playbook --version | head -1)"
else
  echo "Installing ansible via uv..."
  uv tool install ansible
fi

echo ""
echo "Ready. Run: just bootstrap"
