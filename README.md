# dotfiles

Personal Linux desktop setup. One repo — chezmoi manages config files, Ansible handles system packages and shell setup.

## What this sets up

- **Packages** — cross-distro (Debian, Ubuntu, Fedora, Arch) with Hyprland desktop stack, Ghostty, VS Code, Flatpak apps
- **Shell** — zsh with zinit, starship, zoxide, direnv, fzf
- **Desktop** — Hyprland, Waybar, Wofi, SwayNC, Mako, wlogout, hyprpaper
- **Editor** — Neovim (LazyVim), VS Code
- **Git** — opinionated gitconfig with histogram diff, rerere, auto-rebase

## Prerequisites

- `just`
- `chezmoi`
- `git`
- `curl`

## Bootstrap

Clone this repo, run `install.sh` to get uv + ansible, then let `just` do the rest:

```sh
git clone git@github.com:kiyomi015/dotfiles.git ~/dotfiles
cd ~/dotfiles
./install.sh
just bootstrap
```

`install.sh` is idempotent — safe to re-run, skips what is already installed.
`just bootstrap` runs ansible (packages → zsh → dotfiles) and applies chezmoi. Also idempotent.

## Before you run

Edit `home/.chezmoi.toml` with your identity:

```toml
[data]
git_name  = "Your Name"
git_email = "you@example.com"
```

This populates `~/.gitconfig` via the template in `home/dot_gitconfig.tmpl`.

## Common commands

```sh
just bootstrap        # full run — packages, zsh, dotfiles
just check            # dry-run with diff
chezmoi apply         # re-apply dotfiles only, no ansible
```

## Adding a dotfile

```sh
chezmoi add ~/.config/something
git add home/ && git commit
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

Add extension IDs (one per line) to `home/dot_config/Code/User/extensions.txt`. They are installed automatically by `home/bootstrap.sh` when VS Code is present.

## Distro support

| Distro | Package manager | Notes |
|---|---|---|
| Debian | apt | backports enabled |
| Ubuntu | apt | universe + multiverse |
| Fedora | dnf | COPR repos for swaync, wallust, quickshell |
| Fedora Silverblue | rpm-ostree | layered packages |
| Arch Linux | pacman + paru | AUR packages auto-installed |
