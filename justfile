set dotenv-load := false
set shell := ["bash", "-euo", "pipefail", "-c"]

ANSIBLE    := "ansible-playbook"
PLAYBOOK   := justfile_directory() + "/ansible/playbooks/bootstrap.yml"
SRC        := justfile_directory()
COMMIT_MSG := "Update dotfiles"

[doc('List available commands.')]
[group('Help')]
@default:
    just --list

# Pass ansible args + always inject the dotfiles source path
[private]
_run *args:
    ANSIBLE_CONFIG="{{ justfile_directory() }}/ansible.cfg" \
    {{ ANSIBLE }} "{{ PLAYBOOK }}" -K \
    -e "dotfiles_setup_dotfiles_source={{ SRC }}" \
    {{ args }}

[doc('Run the full bootstrap playbook.')]
[group('Bootstrap')]
bootstrap:
    just _run

[doc('Alias for bootstrap.')]
[group('Bootstrap')]
install: bootstrap

[doc('Alias for bootstrap.')]
[group('Bootstrap')]
up: bootstrap

[doc('Run only the packages role.')]
[group('Ansible tags')]
packages:
    just _run --tags packages

[doc('Run only the zsh role.')]
[group('Ansible tags')]
zsh:
    just _run --tags zsh

[doc('Run only the dotfiles role.')]
[group('Ansible tags')]
dotfiles:
    just _run --tags dotfiles

[doc('Apply dotfiles from this repo via chezmoi.')]
[group('Dotfiles')]
dotfiles-apply:
    chezmoi apply --source "{{ SRC }}"

[doc('Add one or more paths to chezmoi source state.')]
[group('Dotfiles')]
dotfiles-add +paths:
    chezmoi add {{ paths }}

[doc('Commit and push pending changes.')]
[group('Dotfiles')]
dotfiles-push:
    cd "{{ justfile_directory() }}" && git add -A && \
    if git diff --cached --quiet; then echo "No changes"; \
    else git commit -m "{{ COMMIT_MSG }}" && git push; fi

[doc('Run bootstrap in check mode with diff output.')]
[group('Validation')]
check:
    just _run --check --diff
