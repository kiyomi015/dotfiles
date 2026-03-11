#!/usr/bin/env python3
"""Generate a sorted/categorized ansible-lint report from the raw pep8 output."""

import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path

INPUT_FILE = Path(".aid/ansible-lint-report.txt")
OUTPUT_FILE = Path(".aid/ansible-lint-report__sorted.txt")

RULE_DESCRIPTIONS = {
    "fqcn[action-core]": (
        "Replace short module names with ansible.builtin.* equivalents.\n"
        "  e.g. 'copy:' -> 'ansible.builtin.copy:'"
    ),
    "fqcn[action]": (
        "Replace short collection module names with fully qualified names.\n"
        "  e.g. 'mount:' -> 'ansible.posix.mount:'"
    ),
    "var-naming[no-role-prefix]": (
        "Variables/registers in roles must be prefixed with the role name.\n"
        "  e.g. in role 'my_role', use 'my_role_varname' not just 'varname'"
    ),
    "name[template]": (
        "Jinja2 expressions in task names must appear at the END of the string.\n"
        "  e.g. 'name: \"Do thing: {{ item }}\"' not 'name: \"{{ item }} doing thing\"'"
    ),
    "name[missing]": ("All tasks must have a 'name:' field."),
    "name[casing]": (
        "Task names must start with an uppercase letter.\n"
        "  e.g. 'name: restart service' -> 'name: Restart service'"
    ),
    "command-instead-of-module": (
        "Use the ansible.builtin.systemd module instead of 'command: systemctl ...'.\n"
        "  The systemd module is idempotent and provides proper change detection."
    ),
    "no-changed-when": (
        "command/shell tasks must declare 'changed_when:' to avoid always reporting changed.\n"
        "  Use 'changed_when: false' for read-only commands."
    ),
    "yaml[line-length]": (
        "Lines exceed 160 characters. Break long Jinja2 expressions across multiple lines\n"
        "  using YAML block scalars or line folding."
    ),
    "yaml[new-line-at-end-of-file]": (
        "Files must end with a newline character.\n  Fix with: sed -i -e '$a\\' <file>"
    ),
    "yaml[empty-lines]": (
        "Too many consecutive blank lines. Maximum allowed is 0 in this context."
    ),
    "jinja[spacing]": (
        "Remove extra spaces inside Jinja2 list/dict literals.\n"
        "  e.g. '[ { 'key': val } ]' -> '[{\"key\": val}]'"
    ),
    "package-latest": (
        "Pin a specific package version instead of using 'state: latest'.\n"
        "  This ensures reproducible deployments."
    ),
    "risky-file-permissions": (
        "File/copy tasks must explicitly set 'mode:' to avoid unsafe permissions.\n"
        "  e.g. add 'mode: \"0644\"' or 'mode: \"0755\"'"
    ),
    "role-name": (
        "Role directory names must match ^[a-z][a-z0-9_]*$ (underscores only, no hyphens).\n"
        "  Rename the role directory or add it to skip_list if renaming is not feasible."
    ),
    "schema[meta]": (
        "Fix platform version value in meta/main.yml.\n"
        "  Valid values are: '6.1', '7.1', '7.2', 'all'"
    ),
    "latest[git]": (
        "Git clone/checkout without a pinned ref will produce different results on each run.\n"
        "  Pin to a specific tag or commit SHA."
    ),
}


def extract_rule_id(violation_line: str) -> str | None:
    """Extract and normalize the rule ID from a single violation line.

    ansible-lint sometimes appends [/] to rule names to indicate a directory
    path (e.g. 'name[casing][/]'). This function strips that suffix so the
    rule ID matches the keys in RULE_DESCRIPTIONS.
    """
    match = re.search(r": ([a-z][a-z0-9_\[\]/-]+?)(?:\[/\])?:", violation_line)
    if not match:
        return None
    rule_id = match.group(1)
    rule_id = re.sub(r"\[/\]$", "", rule_id)
    return rule_id


def main() -> None:
    if not INPUT_FILE.exists():
        print(f"No report found at {INPUT_FILE}")
        return

    all_lines = INPUT_FILE.read_text().splitlines()

    # Keep only lines that look like actual violations (start with a project path)
    violation_lines = [
        line for line in all_lines if line and re.match(r"^ansible/", line)
    ]

    # Group violations by rule ID, preserving the full violation line for output
    violations_by_rule: dict[str, list[str]] = defaultdict(list)
    for violation_line in violation_lines:
        rule_id = extract_rule_id(violation_line)
        if rule_id:
            violations_by_rule[rule_id].append(violation_line)

    # Sort rules so the most frequent violations appear first
    rules_sorted_by_count = sorted(
        violations_by_rule.items(), key=lambda item: -len(item[1])
    )

    with OUTPUT_FILE.open("w") as output:
        output.write("=" * 80 + "\n")
        output.write("ANSIBLE-LINT VIOLATIONS — SORTED BY CATEGORY\n")
        output.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        output.write(f"Total violations: {len(violation_lines)}\n")
        output.write("=" * 80 + "\n")

        output.write("SUMMARY\n")
        output.write("=" * 80 + "\n")
        for rule_id, violations in rules_sorted_by_count:
            output.write(f"  {len(violations):4d}  {rule_id}\n")
        output.write("-" * 80 + "\n")
        output.write(f"  {len(violation_lines):4d}  TOTAL\n")
        output.write("=" * 80 + "\n\n")

        for category_number, (rule_id, violations) in enumerate(
            rules_sorted_by_count, start=1
        ):
            description = RULE_DESCRIPTIONS.get(rule_id, "No description available.")
            output.write("-" * 80 + "\n")
            output.write(
                f"CATEGORY {category_number}: {rule_id} ({len(violations)} violations)\n"
            )
            output.write("-" * 80 + "\n")
            output.write(f"Fix: {description}\n")
            output.write("-" * 80 + "\n\n")
            for violation_line in violations:
                output.write(violation_line + "\n")
            output.write("\n")

    print(
        f"Sorted report written to {OUTPUT_FILE}"
        f" ({len(violation_lines)} violations, {len(rules_sorted_by_count)} categories)"
    )
    INPUT_FILE.unlink()
    print(f"Deleted {INPUT_FILE}")


if __name__ == "__main__":
    main()
