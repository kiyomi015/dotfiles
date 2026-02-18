# dotfiles

Chezmoi source repository for user configuration.

## How it works

- Chezmoi applies dotfiles into your home directory.
- A post-apply hook can run `bootstrap.sh` for user-level tasks.
- `run_onchange_*` scripts run when the tracked files change.

## Setup

If using the sibling repo approach (default):

```bash
just bootstrap
```

If using a remote repo:

```bash
DOTFILES_REPO=git@github.com:you/dotfiles.git just bootstrap
```

## Configure Git identity

Edit `.chezmoi.toml`:

```toml
[data]
git_name = "Your Name"
git_email = "you@example.com"
```

These values are applied to `~/.gitconfig` via `dot_gitconfig.tmpl`.

## Hyprland stack

Included configs:

- `~/.config/hypr/hyprland.conf`
- `~/.config/hypr/hyprpaper.conf`
- `~/.config/waybar/config`
- `~/.config/waybar/style.css`
- `~/.config/wofi/config`
- `~/.config/wofi/style.css`
- `~/.config/mako/config`
- `~/.config/swaync/config.json`
- `~/.config/swaync/style.css`
- `~/.config/wlogout/layout`
- `~/.config/wlogout/style.css`

Make sure your wallpaper path exists:

- `~/Pictures/wallpapers/default.jpg`

## VS Code extensions

Add extension IDs to:

- `~/.config/Code/User/extensions.txt`

They will be installed by `bootstrap.sh` when present.

## Starship preset

The `nerd-font-symbols` preset is stored in:

- `~/.config/starship.toml`

## Common actions

```bash
chezmoi add ~/.zshrc ~/.config/...
chezmoi apply
```

## Next steps (suggestions)

1. Add Hyprland stack packages in the system repo (hyprland, waybar, wofi, mako, hyprpaper, grim, slurp, swappy).
2. Add secrets handling (age or 1Password CLI) if needed.
3. Add host-specific templates in chezmoi (`.tmpl` with `.hostname`).
