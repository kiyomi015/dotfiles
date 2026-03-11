set dotenv-load := false
set shell := ["bash", "-euo", "pipefail", "-c"]

PLAYBOOK := justfile_directory() + "/ansible/playbooks/bootstrap.yml"
SRC := justfile_directory() + "/home"

[private]
_run *args:
    ANSIBLE_CONFIG="{{ justfile_directory() }}/ansible.cfg" \
    uvx ansible-playbook "{{ PLAYBOOK }}" -K \
    -e "dotfiles_setup_dotfiles_source={{ SRC }}" \
    {{ args }}

bootstrap:
    just _run

check:
    just _run --check --diff
