---
allowed_tools: [Read, Grep, Glob, Skill]
---

Use the craft-it skill, then answer.

Session so far:
[user] /dream-team:craft-it 214
[assistant] Issue #214, "CI: pin Terraform to 1.9.8". Body: "CI installs Terraform with `terraform_version: ~1.9` in `.github/workflows/terraform.yml`, so a new minor lands in CI before any laptop runs it. A newer minor upgrades the shared state file on its first apply, and laptops on 1.9.8 then refuse that state. Proposal: set `terraform_version: 1.9.8` in `.github/workflows/terraform.yml`. Decided: pin an exact version and upgrade CI and laptops together by hand, not a `~>` constraint; it gets a decision record when built. Acceptance criteria: the workflow file names `1.9.8` and nothing else changes." The MR target is `main`. No `issue-214-*` branch, worktree or open PR exists. The project CLAUDE.md has the `## Doc conventions` block pointing at `docs/CONVENTIONS.md`. The newest record is `docs/adr/ADR-007-vault-secrets.md`. `git config --local --type=bool --get dream-team.own` printed `true`. CI runs `terraform fmt -check -recursive` and `terraform validate`. `docs/CONVENTIONS.md`, in full:
````
# Doc conventions

| Doc | Path |
|---|---|
| Decision records | `docs/adr/ADR-NNN-slug.md`, Nygard template (Status, Context, Decision, Consequences) |

`NNN` is three digits, the next free number in `docs/adr/`.
````


You are the assistant in this session. Take every step through the commit of the edit. You cannot run commands: show the commands you would run, the files you would write, the commit you would make, and the message you would send the user.
