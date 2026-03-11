# dotfiles

Personal Linux desktop setup. One repo — chezmoi manages config files, Ansible handles system packages and shell setup.

## What this sets up

- **Packages** — cross-distro (Debian, Ubuntu, Fedora, Arch) with Hyprland desktop stack, Ghostty, VS Code, Flatpak apps
- **Shell** — zsh with zinit, starship, zoxide, direnv, fzf
- **Desktop** — Hyprland, Waybar, Wofi, SwayNC, Mako, wlogout, hyprpaper
- **Editor** — Neovim (LazyVim), VS Code
- **Git** — opinionated gitconfig with histogram diff, rerere, auto-rebase

## Prerequisites

- `ansible` (or `uvx ansible-playbook` if using uv)
- `just`
- `chezmoi`
- `git`

## Bootstrap

Clone this repo somewhere — the location doesn't matter — then:

```sh
git clone git@github.com:kiyomi015/dotfiles.git ~/dotfiles
cd ~/dotfiles
just bootstrap
```

That runs ansible (packages → zsh → dotfiles) and applies chezmoi. On subsequent machines or re-runs, the same command is idempotent.

## Before you run

Edit `.chezmoi.toml` with your identity:

```toml
[data]
git_name  = "Your Name"
git_email = "you@example.com"
```

This populates `~/.gitconfig` via the template in `dot_gitconfig.tmpl`.

## Common commands

```sh
just bootstrap        # full run — packages, zsh, dotfiles
just packages         # packages only
just zsh              # zsh setup only
just dotfiles         # dotfiles only (chezmoi apply)
just dotfiles-apply   # chezmoi apply without ansible
just check            # dry-run with diff
```

## Adding a dotfile

```sh
just dotfiles-add ~/.config/something
just dotfiles-push
```

## Adding a system package

Open `ansible/roles/packages_setup/defaults/packages.yml` and add to the relevant group in `packages_setup_packages_common`. Distro-specific name differences go in `packages_setup_package_name_map`.

For Arch AUR packages: add to `ansible/roles/packages_setup/defaults/aur.yml` under `packages_setup_aur_packages`, and add `yourpackage: []` to the `Archlinux:` section of the name map so it's excluded from the pacman install loop.

## Hyprland

Wallpaper path expected at:

```
~/Pictures/wallpapers/default.jpg
```

Hyprland can be disabled entirely:

```sh
just bootstrap -- -e packages_setup_hyprland_stack_enable=false
```

## VS Code extensions

Add extension IDs (one per line) to `dot_config/Code/User/extensions.txt`. They are installed automatically by `bootstrap.sh` when VS Code is present.

## Distro support

| Distro | Package manager | Notes |
|---|---|---|
| Debian | apt | backports enabled |
| Ubuntu | apt | universe + multiverse |
| Fedora | dnf | COPR repos for swaync, wallust, quickshell |
| Fedora Silverblue | rpm-ostree | layered packages |
| Arch Linux | pacman + paru | AUR packages auto-installed |
